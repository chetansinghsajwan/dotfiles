{
    lib,
    pkgs,
    ...
}: let
    ponytailSrc = pkgs.fetchFromGitHub {
        owner = "DietrichGebert";
        repo = "ponytail";
        rev = "c01848810e995f356b91dfcf5d1d24fa8c5dda67";
        hash = "sha256-HEOaEVuNmyjMYNSpZwHJxjfgYRbBqvaqqzYOs4zl7g8=";
    };

    # Ponytail's manifest points `hooks` at files under `./hooks`. Claude Code rejects them
    # ("Path escapes plugin directory") because the Home Manager wrapper links `hooks/` back to
    # the store source. The hooks are inlined into the manifest instead. The `claude-band.json`
    # task-board module, which holds the optional webhook, is dropped.
    ponytail = pkgs.runCommand "ponytail" {
        nativeBuildInputs = [pkgs.jq];
    } ''
        cp -r ${ponytailSrc} $out
        chmod -R u+w $out

        jq --slurpfile hooks ${ponytailSrc}/hooks/claude-codex-hooks.json \
            '.hooks = $hooks[0].hooks | del(.types)' \
            ${ponytailSrc}/.claude-plugin/plugin.json > $out/.claude-plugin/plugin.json
    '';
in {
    # `rtk gain` shows the tokens saved.
    home.packages = [pkgs.rtk];

    programs.claude-code = {
        # rtk rewrites Bash commands (`git status` to `rtk git status`) to cut the output tokens.
        # The hook is declared here instead of `rtk init -g`, which would edit the settings file
        # Home Manager owns.
        settings.hooks.PreToolUse = [
            {
                matcher = "Bash";
                hooks = [
                    {
                        type = "command";
                        command = "${lib.getExe pkgs.rtk} hook claude";
                    }
                ];
            }
        ];

        # Plugins are loaded from the Nix store and pinned by commit, so they are on in every
        # session and need no `/plugin install`. Bump `rev` and `hash` to update one.
        plugins = {
            caveman = pkgs.fetchFromGitHub {
                owner = "JuliusBrussee";
                repo = "caveman";
                rev = "c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97";
                hash = "sha256-Hra/NLY0SHebQ/UtflCmbmQ2+jGlYnNFcRpi0lqNTpE=";
            };

            inherit ponytail;
        };
    };
}

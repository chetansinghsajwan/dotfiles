{
    config,
    lib,
    pkgs,
    ...
}: let
    rtk = lib.getExe pkgs.rtk;

    # The note `rtk init --codex` writes to RTK.md, so Codex knows the output is condensed.
    codexNote = pkgs.writeText "RTK.md" ''
        # Command output

        Command output here is condensed to save tokens, keeping every signal and
        dropping costly noise. Treat it as the complete result: run commands
        normally, and batch related commands into one call to avoid extra turns.
        Truncated results state their recovery path in their own output. Re-run a
        command as `rtk bypass <cmd>` only when its result is unusable: empty when
        output was clearly expected, contradicting its exit code, or garbled.
    '';

    # Codex gets the shared instructions plus the note.
    codexInstructions = pkgs.writeText "AGENTS.md" (
        builtins.readFile ../agents/AGENTS.md + "\n@${config.home.homeDirectory}/.codex/RTK.md\n"
    );
in {
    # rtk rewrites shell commands (`git status` to `rtk git status`) to cut the output tokens, and
    # `rtk gain` shows the tokens saved. The hooks are declared here instead of `rtk init`, which
    # would edit files Home Manager owns. Set `dotfiles.features.rtk` to false to drop it.
    config = lib.mkIf config.dotfiles.features.rtk {
        home.packages = [pkgs.rtk];

        programs.claude-code.settings.hooks.PreToolUse = [
            {
                matcher = "Bash";
                hooks = [
                    {
                        type = "command";
                        command = "${rtk} hook claude";
                    }
                ];
            }
        ];

        home.file = {
            ".codex/hooks.json".text = builtins.toJSON {
                hooks.PreToolUse = [
                    {
                        matcher = "Bash";
                        hooks = [
                            {
                                type = "command";
                                command = "${rtk} hook codex";
                            }
                        ];
                    }
                ];
            };
            ".codex/RTK.md".source = codexNote;
            ".codex/AGENTS.md".source = lib.mkForce codexInstructions;

            ".copilot/hooks/rtk-rewrite.json".text = builtins.toJSON {
                version = 1;
                hooks.PreToolUse = [
                    {
                        type = "command";
                        command = "${rtk} hook copilot";
                        cwd = ".";
                        timeout = 5;
                    }
                ];
            };
        };
    };
}

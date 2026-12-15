{pkgs, ...}: {
    programs.claude-code = {
        # Plugins are loaded from the Nix store and pinned by commit, so they are on in every
        # session and need no `/plugin install`. Bump `rev` and `hash` to update one.
        plugins = {
            caveman = pkgs.fetchFromGitHub {
                owner = "JuliusBrussee";
                repo = "caveman";
                rev = "c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97";
                hash = "sha256-Hra/NLY0SHebQ/UtflCmbmQ2+jGlYnNFcRpi0lqNTpE=";
            };

            ponytail = pkgs.fetchFromGitHub {
                owner = "DietrichGebert";
                repo = "ponytail";
                rev = "c01848810e995f356b91dfcf5d1d24fa8c5dda67";
                hash = "sha256-HEOaEVuNmyjMYNSpZwHJxjfgYRbBqvaqqzYOs4zl7g8=";
            };
        };
    };
}

{llib, ...}: {
    imports =
        [
            ./vscode
            ./zed
            ./git
            ./pickers
            ./docker
            ./nixpkgs
            ./clipboard
            ./fe
            ./ui
            ./fonts
        ]
        ++ (llib.importDir ./.);
}

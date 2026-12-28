{
    inputs = {
        nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";

        llib = {
            url = "path:../lib";
            inputs.nixpkgs.follows = "nixpkgs";
        };

        config = {
            url = "path:../config";
        };

        home-manager = {
            url = "github:nix-community/home-manager/master";
            inputs.nixpkgs.follows = "nixpkgs";
        };

        nur = {
            url = "github:nix-community/nur";
            inputs.nixpkgs.follows = "nixpkgs";
        };

        stylix = {
            url = "github:danth/stylix";
            inputs.nixpkgs.follows = "nixpkgs";
        };

        caelestia-shell = {
            url = "github:caelestia-dots/shell";
            inputs.nixpkgs.follows = "nixpkgs";
        };

        # The agent skills (the pkgs/agents submodule), linked by its Home Manager module.
        agents = {
            url = "path:../pkgs/agents";
            inputs.nixpkgs.follows = "nixpkgs";
        };

        # Splits cargo builds into a cached dependency build and our code.
        crane.url = "github:ipetkov/crane";

        # Our Rust code (pkgs/): the toolkit, the tools and the helix fork.
        lpkgs = {
            url = "path:../pkgs";
            inputs.nixpkgs.follows = "nixpkgs";
            inputs.llib.follows = "llib";
            inputs.crane.follows = "crane";
        };
    };

    outputs = {
        nixpkgs,
        llib,
        config,
        home-manager,
        nur,
        stylix,
        caelestia-shell,
        lpkgs,
        agents,
        ...
    }: let
        homeImports = [
            ./home.nix
            config.modules.default
            agents.homeModules.default
        ];

        extraSpecialArgs = {
            inherit
                llib
                nur
                caelestia-shell
                stylix
                ;

            # Our Rust tools and the helix fork (pkgs/): `packages.<system>.<name>`.
            inherit lpkgs;
        };

        mkHome = {sys}:
            home-manager.lib.homeManagerConfiguration {
                pkgs = nixpkgs.legacyPackages.${sys};
                modules = homeImports;
                inherit extraSpecialArgs;
            };
    in {
        homeConfigurations = llib.forEachSystem (sys: {
            default = mkHome {inherit sys;};
        });

        homeModules.default = {
            config,
            lib,
            ...
        }: {
            home-manager = {
                useUserPackages = true;
                backupFileExtension = "bak";
                overwriteBackup = true;
                inherit extraSpecialArgs;
                users =
                    lib.mapAttrs (_name: u: {
                        imports =
                            homeImports
                            ++ [
                                {
                                    dotfiles.currentUser = u;
                                    # The system-level choice, so the profile knows when kanata is for everyone.
                                    dotfiles.kanata.enable = config.dotfiles.kanata.enable;
                                }
                            ];
                    })
                    config.dotfiles.users;
            };
        };
    };
}

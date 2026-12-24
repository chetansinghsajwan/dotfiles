{
    config,
    lib,
    ...
}: {
    imports = [
        ../shared/system.nix
        ../shared/locale.nix
    ];

    dotfiles = {
        system.isWsl = lib.mkForce true;
        system.isLinux = lib.mkForce true;
        features.gui = lib.mkForce false;
        programs.docker.enable = true;
    };

    # The rootful daemon, so /var/run/docker.sock exists. Rootless needs a user systemd session.
    virtualisation.docker.enable = config.dotfiles.programs.docker.enable;
    users.users.${config.dotfiles.defaultUser.username}.extraGroups = lib.optional config.dotfiles.programs.docker.enable "docker";

    wsl.enable = true;
    wsl.defaultUser = config.dotfiles.defaultUser.username;

    networking.hostName = "nixos-wsl";
    system.stateVersion = config.dotfiles.system.stateVersion.linux;
}

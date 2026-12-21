_: let
    instructions = ./AGENTS.md;
in {
    # The skills are linked by the agents flake (github:chetansinghsajwan/agents), imported in
    # home/flake.nix.
    home.file = {
        ".agents/AGENTS.md".source = instructions;

        # Claude Code reads CLAUDE.md, so it imports the shared file.
        ".claude/CLAUDE.md".text = "@~/.agents/AGENTS.md\n";

        ".codex/AGENTS.md".source = instructions;
        ".gemini/GEMINI.md".source = instructions;
    };

    xdg.configFile."opencode/AGENTS.md".source = instructions;
}

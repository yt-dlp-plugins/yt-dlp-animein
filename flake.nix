{
  description = "yt-dlp-animein";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  outputs =
    { self, nixpkgs }:
    let
      pkgs = nixpkgs.legacyPackages.x86_64-linux;
    in
    {
      packages.x86_64-linux.default = pkgs.python3Packages.buildPythonApplication {
        pname = "yt-dlp-animein";
        version = "2026.12.4";
        src = ./.;
        pyproject = true;

        build-system = with pkgs.python3Packages; [
          uv-build
        ];

        dependencies = with pkgs.python3Packages; [
          yt-dlp
        ];
      };
      devShells.x86_64-linux.default = self.packages.x86_64-linux.default.overrideAttrs (old: {
        nativeBuildInputs = old.nativeBuildInputs ++ [
          pkgs.ruff
          pkgs.uv
          pkgs.mitmproxy
        ];
      });
    };
}

{ pkgs, lib, config, inputs, ... }:

{
  # https://devenv.sh/basics/
  env.GREET = "devenv";

  languages.python = {
    enable = true;
    version = "3.11";
    venv.enable = true;
    uv.enable = true;
    uv.sync.enable = true;
  };

  packages = with pkgs; [
    git
    cudaPackages.cudatoolkit
  ];

  env = {
    PYTHONPATH = "./src";
  };


  # Default example options
  scripts.hello.exec = ''
    echo hello from $GREET
  '';
  enterShell = ''
    hello         # Run scripts directly
    git --version # Use packages
  '';
  enterTest = ''
    echo "Running tests"
    git --version | grep --color=auto "${pkgs.git.version}"
  '';

  # See full reference at https://devenv.sh/reference/options/
}

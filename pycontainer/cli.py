import sys
import argparse

from pycontainer.__init__ import __version__


def create_parser():
    # Main parser for pycontainer (argparse automatically includes -h / --help by default)
    parser = argparse.ArgumentParser(
        prog="pycontainer",
        description="Dockerfile and docker-compose generator."
    )
    
    # -v | --version
    parser.add_argument(
        "-v", "--version", 
        action="version", 
        version=f"%(prog)s {__version__}"
    )

    # Main subcommands
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # 1. Subcommand: create
    parser_create = subparsers.add_parser(
        "create", 
        aliases=["-c"], 
        help="Create a single container",
        description="Generate Docker assets for a single container environment."
    )
    parser_create.add_argument("name", help="Container name")
    _add_common_options(parser_create)

    # 2. Subcommand: create-dev-prod
    parser_dev_prod = subparsers.add_parser(
        "create-dev-prod", 
        aliases=["-C"], 
        help="Create development and production environments",
        description="Generate Docker assets for separate dev and prod environments."
    )
    parser_dev_prod.add_argument("name_dev", help="Development container name")
    parser_dev_prod.add_argument("name_prod", help="Production container name")
    _add_common_options(parser_dev_prod)

    return parser


def _add_common_options(subparser):
    """Adds configurable options/flags to each subcommand."""
    # Allow subcommands to also respond to -v / --version
    subparser.add_argument(
        "-v", "--version", 
        action="version", 
        version=f"pycontainer {__version__}"
    )

    # -p | --port PORT
    subparser.add_argument("-p", "--port", type=int, help="Main port to expose")
    
    # --mysql PORT ROOT_PASSWORD [USER PASSWORD]
    subparser.add_argument(
        "--mysql", 
        nargs="+", 
        metavar="ARGS",
        help="MySQL config: PORT ROOT_PASSWORD [USER PASSWORD]"
    )
    
    # --spark (Boolean flag)
    subparser.add_argument("--spark", action="store_true", help="Include support for Apache Spark")
    
    # --fastapi PORT
    subparser.add_argument("--fastapi", type=int, metavar="PORT", help="Port for FastAPI server")
    
    # --pip (Optional multiple packages)
    subparser.add_argument("--pip", nargs="*", metavar="PKG", help="List of pip packages to install")
    
    # --vs-ext (Optional multiple Visual Studio Code extensions)
    subparser.add_argument("--vs-ext", dest="vs-ext", nargs="*", help="List of VSCode extensions to install")
    
    # --github-extend URL REMOTE_NAME
    subparser.add_argument(
        "--github-extend", 
        nargs=2, 
        metavar=("URL", "REMOTE_NAME"),
        help="Extend template from a GitHub repository."
    )


def test():
    parser = create_parser()

    mock_args = [
        "create", "my-backend",
        "-p", "8080",
        "--fastapi", "8080",
        "--pip", "requests", "pydantic"
    ]

    args = parser.parse_args(mock_args)

    print("--- 1. Direct Attribute Access ---")
    print(f"Selected Command : {args.command}")
    print(f"Container Name   : {args.name}")
    print(f"Port             : {args.port}")
    print(f"FastAPI Port     : {args.fastapi}")
    print(f"Spark Enabled?   : {args.spark}")
    print(f"Pip Packages     : {args.pip}")

    if args.mysql:
        print(f"\nMySQL Config Raw Arguments: {args.mysql}")

    print(f"\nGithub Extend    : {args.github_extend}")

    print("\n--- 2. Dictionary Access via vars() ---")
    args_dict = vars(args)
    print("Full Dict:", args_dict)


def main():
    # Shortcut to run internal test suite
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test()
        return

    parser = create_parser()
    
    # If no arguments are provided at all, show help text
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    # Let argparse parse execution flags like -h, --help, -v, --version, or subcommands automatically
    args = parser.parse_args()
    
    # Ready for file generation execution logic!
    print("Successfully parsed command:")
    print(vars(args))


if __name__ == "__main__":
    main()
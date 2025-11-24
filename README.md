# Simple dtach

Simple dtach (`sdetach`) is a wrapper around the dtach command-line utiity to make it slighty easier to use. It keeps `dtach` sessions in a standard location removing the need to specify sessions with `-A`.

`dtach` is a simplified alternative to tmux which allows you to detach and reattach your terminal to a running process, but it does not completely hijack your terminal like `screen` and `tmux` do. I am using this to have persistent ssh connections to a remote machine while running `tmux` locally.


## Usage
To run cat in a way which can be detached run `sdtach cat`.  You can use Ctrl-T (rather than dtach's `Ctrl-\`) to detach from an existing session.
To reattach use `sdtach`. 

If you want to have several processes at the same time you can use `sdtach -n name`.


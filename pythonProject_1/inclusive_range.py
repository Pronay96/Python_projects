def inc_range(*args):
    num_args = len(args)
    start = 0
    step = 1

    # Argument Check
    if num_args < 0:
        raise TypeError(f'expected at least 1 argument, got {num_args}')
    elif num_args == 1:
        stop = args[0]
    elif num_args == 2:
        (start, stop) = args
    elif num_args == 3:
        (start, stop, step) = args
    else: raise TypeError(f'expected at most 3 argument, got {num_args}')

    # Generator
    i = start
    while i <= stop:
        yield i
        i += step

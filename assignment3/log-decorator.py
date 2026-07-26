
# Task 1: Writing and Testing a Decorator
import logging

# Setup logger configuration
logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))


def logger_decorator(func):
    def wrapper(*args, **kwargs):
        func_name = func.__name__
        pos_params = list(args) if args else "none"
        kw_params = dict(kwargs) if kwargs else "none"

        result = func(*args, **kwargs)

        logger.log(logging.INFO, f"function: {func_name}")
        logger.log(logging.INFO, f"positional parameters: {pos_params}")
        logger.log(logging.INFO, f"keyword parameters: {kw_params}")
        logger.log(logging.INFO, f"return: {result}")

        return result

    return wrapper


# Function 1: No parameters, returns nothing
@logger_decorator
def greet():
    print("Hello, World!")


# Function 2: Variable positional parameters, returns True
@logger_decorator
def sum_and_check(*args):
    return True


# Function 3: No positional parameters, variable keyword parameters, returns logger_decorator
@logger_decorator
def kwargs_meta(**kwargs):
    return logger_decorator


if __name__ == "__main__":
    print("Executing Task 1...")
    greet()
    sum_and_check(10, 20, 30)
    kwargs_meta(setting="active", debug=True)
    print("Task 1 complete. Check ./decorator.log for output.")
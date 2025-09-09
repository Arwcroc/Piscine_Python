import time

seconds = time.time()
formatted_seconds = "{0:,}".format(round(seconds, 4))

print(
    f"Seconds since January 1, 1970: {formatted_seconds} "
    f"or {seconds:.2e} in scientific notation"
)
print(time.strftime('%b %d %Y'))

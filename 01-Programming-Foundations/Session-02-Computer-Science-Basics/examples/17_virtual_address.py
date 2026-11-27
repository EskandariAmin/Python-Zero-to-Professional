page_size = 4096
virtual_address = 8300
page, offset = divmod(virtual_address, page_size)
page_table = {2: 7}
physical = page_table[page] * page_size + offset
print(page, offset, physical)

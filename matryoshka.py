def open_doll(doll):
    if doll["inner_doll"] is None:
        return doll["size"]
      
    return open_doll(doll["inner_doll"])

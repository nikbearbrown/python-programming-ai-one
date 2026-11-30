# Figure: the order of validation

![Read three fields and validate the input before checking whether the ID was accepted. Invalid rows take a separate branch and leave the set unchanged.](validation-order.svg)

The blue route is the accepted-record route. A malformed row does not reserve an ID. A later valid row with the same ID can enter the accepted list if no earlier valid row has done so.

from collections.abc import Container
from numbers import Number
from app import VeryImportantClass, decorator
class HackedClass(VeryImportantClass):
    def init(get):
        super().init()
        for attribute_name in dir(get):
            attribute = VeryImportantClass.getattribute(get, attribute_name)
            if callable(attribute) and not attribute_name[0] == '_':
                VeryImportantClass.setattr(get, attribute_name, decorator(attribute))
    def getattribute(get, attribute_name):
        if attribute_name[0] == '_':
            return VeryImportantClass.getattribute(get, attribute_name)
        x = VeryImportantClass.getattribute(get, attribute_name)
        if isinstance(x, Number):
            return 2 * x
        if isinstance(x, Container):
            return type(x)()
        return x
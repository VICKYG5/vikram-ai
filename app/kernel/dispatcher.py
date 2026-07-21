"""
Kernel Dispatcher
"""

from app.kernel.config.feature_flags import flags


class Dispatcher:

    def enabled(self,name):

        return getattr(flags,name,False)


dispatcher=Dispatcher()

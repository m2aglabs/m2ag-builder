#  Copyright (c) 2021. https://m2aglabs.com
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.
#

import importlib


try:
    import board
    import busio
except(ImportError, RuntimeError, ModuleNotFoundError):
    pass


class Core:

    def __init__(self, config, logging, publish_callback):

        try:
            self.i2c = busio.I2C(board.SCL, board.SDA)
            self.i2c_enabled = True
        except(ValueError, NameError):
            self.i2c_enabled = False

        self.components = {}
        # Create a dict with desired modules in it
        # Check component map and create a list of devices to create
        build = config['enabled']  # to build
        conf = config['available']  # available
        for k in build:
            # generate a class -- multiple things can map to one service class.
            if k in self.components:
                continue
            try:
                module = importlib.import_module('device.helpers.' + k)
                class_ = getattr(module, k.capitalize())
            except ModuleNotFoundError:
                # TODO: add other hardware -- spi, etc
                module = importlib.import_module('device.generici2c')
                class_ = getattr(module, 'GenericI2c')
            # TODO: refactor this
            if 'svc' in conf[k]['service']['init'] and conf[k]['service']['init']['svc'] == 'i2c':
                if self.i2c_enabled:
                    cl = class_(conf[k]['service'], logging,
                                self.i2c, publish_callback)
                else:
                    logging.error(f'{k} requires i2c to be enabled - skipping')
                    continue
            else:
                cl = class_(conf[k]['service'], logging, publish_callback)
            cl.start()
            self.components[k] = cl


if __name__ == '__main__':
    pass

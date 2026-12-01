#  Copyright (c) 2021. https://m2aglabs.com
#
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


class I2cWrapper:
    @staticmethod
    def wrap(config, logging, i2c):
        wrapped = config['init']['driver']
        lib = {}
        try:
            # TODO -- what to do about multiple modules --
            lib[wrapped] = importlib.import_module(wrapped)
        except ModuleNotFoundError:
            logging.error(f'{wrapped} driver not installed')
            return
        try:
            component = getattr(lib[wrapped],
                                     config['init']['device'])(i2c, address=int(config['init']['address'], 16))
        except:  # TODO: what should the exception be?
            logging.error(f'{wrapped} did not initialize')
            return None
        # TODO: set startup attributes
        if 'attr' in config and len(config['attr']) > 0:
            for i in config['attr']:
                if type(config['attr'][i]) == dict:
                    t = config['attr'][i]
                    for s in t:
                        # get an enum from a module
                        try:
                            setattr(component, i, getattr(lib[s], t[s]))
                        except AttributeError:
                            logging.warning(f'{wrapped} attribute {i} was not set to {s} {t[s]}')
                else:
                    try:
                        setattr(component, i, config['attr'][i])
                    except AttributeError:
                        logging.warning(f'{wrapped} attribute {i} was not set to {config["attr"][i]}')
        return component


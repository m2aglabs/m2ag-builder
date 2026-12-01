#  Copyright (c) 2021 m2ag.labs (https://m2aglabs.com)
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
import logging
import threading
import time
import sys

from device.i2cwrapper import I2cWrapper


class GenericI2c(threading.Thread):

    def __init__(self, _config, _logging, _i2c, _callback):
        threading.Thread.__init__(self)
        self.offsets = {}
        if 'offsets' in _config['init']:
            self.offsets = _config['init']['offsets']
        self.frequency = 3
        if 'frequency' in _config['init']:
            self.frequency = _config['init']['frequency']
        if 'name' in _config['init']:
            self.name = _config['init']['name']
        else:
            self.name = _config['init']['device'].lower()
        self.data = []
        if 'data' in _config['init']:
            self.data = _config['init']['data']
        self.enable = True
        self.callback = _callback
        self.logging = _logging

        self.component = I2cWrapper.wrap(_config, _logging, _i2c)
        if self.component is None:
            logging.error(self.name + " component did not initialize")
            self.enable = False
        # TODO: if component is None send message

    def run(self):
        sequence = 0
        while self.enable:
            payload = {}
            if type(self.data) is dict:
                for i in self.data:
                    payload = self.exe(self.data)
            else:
                # output is from a property
                for i in self.data:
                    payload[i] = self.get(i)

            logging.debug(payload)
            sequence += 1
            if sequence > 1000:
                sequence = 0
            self.callback(self.name, {self.name: payload})
            time.sleep(self.frequency)

    def stop(self):
        self.enable = False
        sys.exit(0)

    def get(self, val):
        try:
            if self.offsets is not None and val in self.offsets:
                return getattr(self.component, val) + self.offsets[val]
            else:
                return getattr(self.component, val)
        except AttributeError:
            self.logging.error(f'{self.component} {val} was not found')
            return {'error': -1}

    def set(self, val):
        try:
            setattr(self.component, getattr(self.component, val[0]), val[1])
            self.get(val[0])
        except AttributeError:
            self.logging.error(
                f'{self.component} could not set {val[0]} to {val[1]}')
            return {'error': -1}

    def exe(self, cmd):
        # TODO: check for data to return
        for _c in cmd:
            try:
                method = getattr(self.component, _c)
                return method(*cmd[_c])
            except:
                self.logging.error(
                    f'{self.component} could not execute {_c}')
            return {'error': -1}

    def dispatch(self, cmd):
        # TODO: check for correct packet format
        if cmd["c"] == "g":
            cmd["d"] = self.get(cmd["p"])
        elif cmd["c"] == "s":
            cmd["d"] = self.set(cmd["p"])
        elif (cmd["c"]) == "e":
            cmd["d"] = self.exe(cmd["p"])
        else:
            cmd["d"] = "error: command not recognized"
        self.callback(self.name, cmd)


if __name__ == '__main__':
    pass

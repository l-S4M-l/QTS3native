from PyQt5 import QtWidgets, QtCore
import struct
import math
import json

class analog_stick:
    click:bool   = False
    x_axis:float = 0
    y_axis:float = 0
class Controller:
    DPAD_UP:bool                = False
    DPAD_DOWN:bool              = False
    DPAD_LEFT:bool              = False
    DPAD_RIGHT:bool             = False
    START:bool                  = False
    SELECT:bool                 = False
    LEFT_SHOULDER:bool          = False
    RIGHT_SHOULDER:bool         = False
    A:bool                      = False
    B:bool                      = False
    X:bool                      = False
    Y:bool                      = False
       
    left_trigger:float          = 0
    right_trigger:float         = 0

    left_stick:analog_stick     = analog_stick()
    right_stick:analog_stick    = analog_stick()

    def _to_dict(self):
        """
        TESTING NOT TO BE USE IN PRODUCTION
        """

        button_vals = {
          "DPAD_UP": self.DPAD_UP,
          "DPAD_DOWN": self.DPAD_DOWN,
          "DPAD_LEFT": self.DPAD_LEFT,
          "DPAD_RIGHT": self.DPAD_RIGHT,
          "START": self.START,
          "SELECT": self.SELECT,
          "LEFT_THUMB": self.left_stick.click,
          "RIGHT_THUMB": self.right_stick.click,
          "LEFT_SHOULDER": self.LEFT_SHOULDER,
          "RIGHT_SHOULDER": self.RIGHT_SHOULDER,
          "A": self.A,
          "B": self.B,
          "X": self.X,
          "Y": self.Y,
          "left_trigger": self.left_trigger,
          "right_trigger": self.right_trigger 
        }

        stick_vals = {
                "left_stick": (
                    self.left_stick.x_axis,
                    self.left_stick.y_axis
                ),
                "right_stick": (
                    self.right_stick.x_axis,
                    self.right_stick.y_axis
                ),
            }
        
        new_state = {
                "stick_values": stick_vals,
                "buttons": button_vals
            }
        
        return new_state

class native_offset_values:
    def __init__(self):
        self.X_button_value_offset          = 0x40117B44
        self.Y_button_value_offset          = 0x40117B48
        self.A_button_value_offset          = 0x40117B3C
        self.B_button_value_offset          = 0x40117B40
        self.dpad_up_button_value_offset    = 0x40117AA8
        self.dpad_down_button_value_offset  = 0x40117AAC
        self.dpad_left_button_value_offset  = 0x40117AB0
        self.dpad_right_button_value_offset = 0x40117B18
        self.start_button_value_offset      = 0x40117B1C
        self.select_button_value_offset     = 0x40117B20
        self.rb_button_value_offset         = 0x40117B30
        self.lb_button_value_offset         = 0x40117B2C
        self.left_stick_button_offset       = 0x40117B24
        self.right_stick_button_offset      = 0x40117B28

        self.right_stick_right_offset       = 0x40117B5C
        self.right_stick_left_offset        = 0x40117B60
        self.right_stick_down_offset        = 0x40117B68
        self.right_stick_up_offset          = 0x40117B64

        self.left_stick_right_offset        = 0x40117B4C
        self.left_stick_left_offset         = 0x40117B50
        self.left_stick_down_offset         = 0x40117B58
        self.left_stick_up_offset           = 0x40117B54
        
        self.left_trigger_offset            = 0x40117B34
        self.right_trigger_offset           = 0x40117B38

        self.menu_show_byte                 = 0x40178B30
        self.menu_text_pointer              = 0x41869EAC


    def from_dict(self, offset_dict):
        if offset_dict["controller_offsets"] != None:
            self.X_button_value_offset          = offset_dict["controller_offsets"].get("X_button_value_offset", self.X_button_value_offset)
            self.Y_button_value_offset          = offset_dict["controller_offsets"].get("Y_button_value_offset", self.Y_button_value_offset)
            self.A_button_value_offset          = offset_dict["controller_offsets"].get("A_button_value_offset", self.A_button_value_offset)
            self.B_button_value_offset          = offset_dict["controller_offsets"].get("B_button_value_offset", self.B_button_value_offset)
            self.dpad_up_button_value_offset    = offset_dict["controller_offsets"].get("dpad_up_button_value_offset", self.dpad_up_button_value_offset)
            self.dpad_down_button_value_offset  = offset_dict["controller_offsets"].get("dpad_down_button_value_offset", self.dpad_down_button_value_offset)
            self.dpad_left_button_value_offset  = offset_dict["controller_offsets"].get("dpad_left_button_value_offset", self.dpad_left_button_value_offset)
            self.dpad_right_button_value_offset = offset_dict["controller_offsets"].get("dpad_right_button_value_offset", self.dpad_right_button_value_offset)
            self.start_button_value_offset      = offset_dict["controller_offsets"].get("start_button_value_offset", self.start_button_value_offset)
            self.select_button_value_offset     = offset_dict["controller_offsets"].get("select_button_value_offset", self.select_button_value_offset)
            self.rb_button_value_offset         = offset_dict["controller_offsets"].get("rb_button_value_offset", self.rb_button_value_offset)
            self.lb_button_value_offset         = offset_dict["controller_offsets"].get("lb_button_value_offset", self.lb_button_value_offset)
            self.left_stick_button_offset       = offset_dict["controller_offsets"].get("left_stick_button_offset", self.left_stick_button_offset)
            self.right_stick_button_offset      = offset_dict["controller_offsets"].get("right_stick_button_offset", self.right_stick_button_offset)

            self.right_stick_right_offset       = offset_dict["controller_offsets"].get("right_stick_right_offset", self.right_stick_right_offset)
            self.right_stick_left_offset        = offset_dict["controller_offsets"].get("right_stick_left_offset", self.right_stick_left_offset)
            self.right_stick_down_offset        = offset_dict["controller_offsets"].get("right_stick_down_offset", self.right_stick_down_offset)
            self.right_stick_up_offset          = offset_dict["controller_offsets"].get("right_stick_up_offset", self.right_stick_up_offset)

            self.left_stick_right_offset        = offset_dict["controller_offsets"].get("left_stick_right_offset", self.left_stick_right_offset)
            self.left_stick_left_offset         = offset_dict["controller_offsets"].get("left_stick_left_offset", self.left_stick_left_offset)
            self.left_stick_down_offset         = offset_dict["controller_offsets"].get("left_stick_down_offset", self.left_stick_down_offset)
            self.left_stick_up_offset           = offset_dict["controller_offsets"].get("left_stick_up_offset", self.left_stick_up_offset)

            self.left_trigger_offset            = offset_dict["controller_offsets"].get("left_trigger_offset", self.left_trigger_offset)
            self.right_trigger_offset           = offset_dict["controller_offsets"].get("right_trigger_offset", self.right_trigger_offset)

            self.menu_show_byte                 = offset_dict["render_offset"].get("menu_show_byte", self.menu_show_byte)
            self.menu_text_pointer              = offset_dict["render_offset"].get("menu_text_pointer", self.menu_text_pointer)

class ControllerThread(QtCore.QThread):
    state_changed = QtCore.pyqtSignal(object)
    controller = Controller()
    MODULE_NAME = ""

    def __init__(self, parent=None, game_memory_client=None):
        super().__init__(parent)

        self._running = True
        self.stick_deadzone = 8000
        self.trigger_deadzone = 30

        if game_memory_client == None:
            raise ValueError("game_memory_client is required.")
        
        self.game_memory_client = game_memory_client

        offsets = native_offset_values()

        self.X_button_value_offset          = offsets.X_button_value_offset
        self.Y_button_value_offset          = offsets.Y_button_value_offset
        self.A_button_value_offset          = offsets.A_button_value_offset
        self.B_button_value_offset          = offsets.B_button_value_offset
        self.dpad_up_button_value_offset    = offsets.dpad_up_button_value_offset
        self.dpad_down_button_value_offset  = offsets.dpad_down_button_value_offset
        self.dpad_left_button_value_offset  = offsets.dpad_left_button_value_offset
        self.dpad_right_button_value_offset = offsets.dpad_right_button_value_offset
        self.start_button_value_offset      = offsets.start_button_value_offset
        self.select_button_value_offset     = offsets.select_button_value_offset
        self.rb_button_value_offset         = offsets.rb_button_value_offset
        self.lb_button_value_offset         = offsets.lb_button_value_offset
        self.left_stick_button_offset       = offsets.left_stick_button_offset
        self.right_stick_button_offset      = offsets.right_stick_button_offset

        self.right_stick_right_offset       = offsets.right_stick_right_offset
        self.right_stick_left_offset        = offsets.right_stick_left_offset
        self.right_stick_down_offset        = offsets.right_stick_down_offset
        self.right_stick_up_offset          = offsets.right_stick_up_offset
    
        self.left_stick_right_offset        = offsets.left_stick_right_offset
        self.left_stick_left_offset         = offsets.left_stick_left_offset
        self.left_stick_down_offset         = offsets.left_stick_down_offset
        self.left_stick_up_offset           = offsets.left_stick_up_offset

        self.left_trigger_offset            = offsets.left_trigger_offset
        self.right_trigger_offset           = offsets.right_trigger_offset


        self.X_button_value = None
        self.Y_button_value = None
        self.A_button_value = None
        self.B_button_value = None
        self.dpad_up_button_value = None
        self.dpad_down_button_value = None
        self.dpad_left_button_value = None
        self.dpad_right_button_value = None
        self.start_button_value = None
        self.select_button_value = None
        self.rb_button_value = None
        self.lb_button_value = None
        self.left_stick_button = None
        self.right_stick_button = None
        self.right_stick_right = None
        self.right_stick_left = None
        self.right_stick_down = None
        self.right_stick_up = None
        self.left_stick_right = None
        self.left_stick_left = None
        self.left_stick_down = None
        self.left_stick_up = None
        self.left_trigger = None
        self.right_trigger = None

    def read_all_values(self):
        game_var_list = [
            self.X_button_value_offset,
            self.Y_button_value_offset,
            self.A_button_value_offset,
            self.B_button_value_offset,
            self.dpad_up_button_value_offset,
            self.dpad_down_button_value_offset,
            self.dpad_left_button_value_offset,
            self.dpad_right_button_value_offset,
            self.start_button_value_offset,
            self.select_button_value_offset,
            self.rb_button_value_offset,
            self.lb_button_value_offset,
            self.left_stick_button_offset,
            self.right_stick_button_offset,
            self.right_stick_right_offset,
            self.right_stick_left_offset,
            self.right_stick_down_offset,
            self.right_stick_up_offset,
            self.left_stick_right_offset,
            self.left_stick_left_offset,
            self.left_stick_down_offset,
            self.left_stick_up_offset,
            self.left_trigger_offset,
            self.right_trigger_offset,
        ]

        controller_list = self.game_memory_client.read_byte_list(game_var_list, size=4)

        self.X_button_value =          controller_list[0 ]
        self.Y_button_value =          controller_list[1 ]
        self.A_button_value =          controller_list[2 ]
        self.B_button_value =          controller_list[3 ]
        self.dpad_up_button_value =    controller_list[4 ]
        self.dpad_down_button_value =  controller_list[5 ]
        self.dpad_left_button_value =  controller_list[6 ]
        self.dpad_right_button_value = controller_list[7 ]
        self.start_button_value =      controller_list[8 ]
        self.select_button_value =     controller_list[9 ]
        self.rb_button_value =         controller_list[10]
        self.lb_button_value =         controller_list[11]
        self.left_stick_button =       controller_list[12]
        self.right_stick_button =      controller_list[13]
        self.right_stick_right =       controller_list[14]
        self.right_stick_left =        controller_list[15]
        self.right_stick_down =        controller_list[16]
        self.right_stick_up =          controller_list[17]
        self.left_stick_right =        controller_list[18]
        self.left_stick_left =         controller_list[19]
        self.left_stick_down =         controller_list[20]
        self.left_stick_up =           controller_list[21]
        self.left_trigger =            controller_list[22]
        self.right_trigger =           controller_list[23]


    def apply_analog_deadzone(self, value):
        return value if abs(value) >= self.stick_deadzone else 0
    
    def apply_trigger_deadzone(self, value):
        return value if abs(value) >= self.trigger_deadzone else 0
    
    def read(self, address:int, size:int):
        return self.game_memory_client.read_bytes(address, size)
    
    def read_button_value(self,button_value):
        button_value = struct.unpack(">f", button_value)[0]

        return button_value == 1
    
    def read_analog_stick_value(self, low_value, high_value):
        stick_range = 32767

        low_val_unmapped:float = struct.unpack(">f", low_value)[0]
        low_val_mapped = (low_val_unmapped * stick_range)* -1

        high_val_unmapped:float = struct.unpack(">f", high_value)[0]
        high_val_mapped = high_val_unmapped * stick_range


        return high_val_mapped + low_val_mapped

    def read_trigger_value(self, stick_value):
        trigger_range = 255
        trigger_val:float = struct.unpack(">f", stick_value)[0]
        
        return trigger_val * trigger_range
    
    def run(self):
        while self._running:
            self.read_all_values()


            self.controller.left_stick.x_axis = self.apply_analog_deadzone(self.read_analog_stick_value(
                        self.left_stick_left,
                        self.left_stick_right
                    ))

            self.controller.left_stick.y_axis = self.apply_analog_deadzone(self.read_analog_stick_value(
                        self.left_stick_down,
                        self.left_stick_up
                    ))
            
            self.controller.right_stick.x_axis = self.apply_analog_deadzone(self.read_analog_stick_value(
                        self.right_stick_left,
                        self.right_stick_right
                    ))
            self.controller.right_stick.y_axis = self.apply_analog_deadzone(self.read_analog_stick_value(
                        self.right_stick_down,
                        self.right_stick_up
                    ))
            
            self.controller.DPAD_UP           = self.read_button_value(self.dpad_up_button_value)
            self.controller.DPAD_DOWN         = self.read_button_value(self.dpad_down_button_value)
            self.controller.DPAD_LEFT         = self.read_button_value(self.dpad_left_button_value)
            self.controller.DPAD_RIGHT        = self.read_button_value(self.dpad_right_button_value)
            self.controller.START             = self.read_button_value(self.start_button_value)
            self.controller.SELECT            = self.read_button_value(self.select_button_value)
            self.controller.left_stick.click  = self.read_button_value(self.left_stick_button)
            self.controller.right_stick.click = self.read_button_value(self.right_stick_button)
            self.controller.LEFT_SHOULDER     = self.read_button_value(self.lb_button_value)
            self.controller.RIGHT_SHOULDER    = self.read_button_value(self.rb_button_value)
            self.controller.A                 = self.read_button_value(self.A_button_value)
            self.controller.B                 = self.read_button_value(self.B_button_value)
            self.controller.X                 = self.read_button_value(self.X_button_value)
            self.controller.Y                 = self.read_button_value(self.Y_button_value)
            self.controller.left_trigger      = self.apply_trigger_deadzone(self.read_trigger_value(self.left_trigger))
            self.controller.right_trigger     = self.apply_trigger_deadzone(self.read_trigger_value(self.right_trigger))

            #print(json.dumps(self.controller._to_dict()))

            self.state_changed.emit(self.controller)
            self.msleep(3)


    def stop(self):
        self._running = False
        self.wait()

class skate_3_internal_menu_controller:
    DEBUG = True
    MODULE_NAME = ""

    def __init__(self, game_memory_client=None):
        if game_memory_client == None:
            raise ValueError("game_memory_client is required.")
        
        offsets = native_offset_values()

        self.game_memory_client = game_memory_client

        self.menu_show_byte = offsets.menu_show_byte
        self.menu_text_address = offsets.menu_text_pointer

        self.default_text = "Wireless controller has been disconnected, please reconnect the wireless controller"

        self.selected_index = 0
        self.current_text = ""

        self.line_count = 7

    def read(self, address:int, size:int):
        return self.game_memory_client.read_bytes(address, size)
    
    def write(self, address:int, value):
        if isinstance(value, bool):
            value = bytes([1 if value else 0])
        elif isinstance(value, str):
            value = value.encode("utf-8")
        
        return self.game_memory_client.write_bytes(address, value)

    def show(self, on:bool = True):
        self.write(self.menu_show_byte, on)

    def set_text(self,text:str, title):

        final_text = ""
        text_lines = text.split("\n")
        for index_val, text_line in enumerate(text_lines):
            if index_val == self.selected_index:
                text_lines[index_val] = f">{text_line}"
        
        render_range = (0,self.line_count)

        floor = math.floor((self.line_count-1)/2)
        ceil  =  math.ceil((self.line_count-1)/2)
        length = len(text_lines)

        if length <= self.line_count:
            render_range = (0, length)
        elif self.selected_index >= length - ceil:
            render_range = (length - self.line_count, length)
        elif self.selected_index <= ceil:
            render_range = (0, self.line_count)

        else:
            render_range = (
                self.selected_index - ceil,
                self.selected_index + floor + 1
            )
        

        for index_val in range(render_range[0], render_range[1]):
            final_text = f"{final_text}^{text_lines[index_val]}"

        final_text = f"{title}^{final_text}"

        self.write(self.menu_text_address,f"{final_text}\x00")

    def set_default_text(self):
        self.write(self.menu_text_address,f"{self.default_text}\x00")

    def aob_scan_between_regions_all(self, start_address: int, end_address: int, aob: bytes) -> tuple[int, ...]:
        if start_address >= end_address:
            return ()

        found_addresses = []
        chunk_size = 1024 * 1024
        pattern_length = len(aob)

        if pattern_length == 0:
            return ()

        overlap = pattern_length - 1
        current_address = start_address

        while current_address < end_address:
            bytes_to_read = min(chunk_size, end_address - current_address)

            try:
                memory_chunk = self.read(current_address, bytes_to_read)
            except Exception:
                current_address += chunk_size
                continue

            search_offset = 0

            while True:
                found_at = memory_chunk.find(aob, search_offset)

                if found_at == -1:
                    break

                found_addresses.append(current_address + found_at)
                search_offset = found_at + 1

            current_address += chunk_size - overlap if overlap > 0 else chunk_size

        return tuple(found_addresses)



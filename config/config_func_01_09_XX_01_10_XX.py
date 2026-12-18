from collections import OrderedDict
from canedge_manager import CANedgeType, CANedgeTools

def config_func(tools: CANedgeTools, index: int, device_type: CANedgeType, device_id: str, config_old: OrderedDict, config_new: OrderedDict) -> OrderedDict:
    """
    CANedge configuration update function
    :param tools: A collection of tools used for device configuration
    :param index: Consecutive device index (from 0)
    :param device_type: Device type
    :param device_id: Device ID
    :param config_old: The current device configuration
    :param config_new: The new default device configuration
    :return: Update configuration
    """

    # Firmware 01.09.XX to 01.10.XX configuration migration example
    # Changes from 01.09.XX to 01.10.XX relevant for configuration migration:
    # - New required IMU rate setting on GNSS variants ("gnss/imu_rate"). Set to 0 (5 Hz), the 01.09 IMU rate

    # For CE1G, CE2G and CE3G, add the IMU rate setting if missing
    if device_type in [CANedgeType.CANEDGE1G, CANedgeType.CANEDGE2G, CANedgeType.CANEDGE3G]:
        if "imu_rate" not in config_old["gnss"]:
            config_old["gnss"]["imu_rate"] = 0

    # Return updated config
    return config_old

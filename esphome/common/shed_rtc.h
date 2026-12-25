#pragma once
// Values that survive deep sleep but not a power cut.
#include <cstdint>
#include <esp_attr.h>
RTC_DATA_ATTR static uint32_t rtc_wakes = 0;
RTC_DATA_ATTR static uint32_t rtc_awake_ms = 0;
RTC_DATA_ATTR static uint32_t rtc_sleep_s = 0;    // how long the last sleep was meant to be

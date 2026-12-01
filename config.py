"""Settings for the experiment. Change these numbers to model a different job."""

SOURCE = "gb"          # "gb" works today. "uz" needs an Uzbek data source (see README).
JOB_POWER_KW = 10      # assumed electrical power of the flexible job
JOB_HOURS = 4          # how long the job runs
MAX_DELAY_HOURS = 12   # the job may be postponed by at most this long

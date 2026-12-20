All recently played Men's match data in CSV format
==================================================

The background
--------------

As an experiment, after being asked by a user of the site, I started
converting the YAML data provided on the site into a CSV format. That
initial version was heavily influenced by the format used by the baseball
project Retrosheet. I wasn't sure of the usefulness of my CSV format, but
nothing better was suggested so I persisted with it. Later Ashwin Raman
(https://twitter.com/AshwinRaman_) send me a detailed example of a format
he felt might work and, liking what I saw, I started to produce data in
a slightly modified version of that initial example.

This particular zip folder contains the CSV data for...
  All recently played Men's matches
...for which we have data.

How you can help
----------------

Providing feedback on the data would be the most helpful. Tell me what you
like and what you don't. Is there anything that is in the JSON data that
you'd like to be included in the CSV? Could something be included in a better
format? General views and comments help, as well as incredibly detailed
feedback. All information is of use to me at this stage. I can only improve
the data if people tell me what does works and what doesn't. I'd like to make
the data as useful as possible but I need your help to do it. Also, which of
the 2 CSV formats do you prefer, this one or the original? Ideally I'd like
to settle on a single CSV format so what should be kept from each?

Finally, any feedback as to the licence the data should be released under
would be greatly appreciated. Licensing is a strange little world and I'd
like to choose the "right" licence. My basic criteria may be that:

  * the data should be free,
  * corrections are encouraged/required to be reported to the project,
  * derivative works are allowed,
  * you can't just take data and sell it.

Feedback, pointers, comments, etc on licensing are welcome.

The format of the data
----------------------

Full documentation of this CSV format can be found at:
  https://cricsheet.org/format/csv_ashwin/
but the following is a brief summary of the details...

This format consists of 2 files per match, although you can get all of
the ball-by-ball data from just one of the files. The files for a match
are named <id>.csv (for the ball-by-ball data), and <id>_info.csv (for
the match info), where <id> is the Cricinfo id for the match. The
ball-by-ball file contains one row per delivery in the match, while the
match info file contains match information such as dates the match was
played, the outcome, and lists of the players involved in the match.

The match info file format
--------------------------

The info section contains the information on the actual match, such as
when and where it was played, any event it was part of, the type of
match etc. The fields included in the info section will each appear as
one or more rows in the data. Some of the fields are required, whereas
some are optional. If a field has multiple values, such as team, then
each value will appear on a row of it's own.

The ball-by-ball file format
----------------------------

The first row of each ball-by-ball CSV file contains the headers for the
file, with each subsequent row providing details on a single delivery.
The headers in the file are:

  * match_id
  * season
  * start_date
  * venue
  * innings
  * ball
  * batting_team
  * bowling_team
  * striker
  * non_striker
  * bowler
  * runs_off_bat
  * extras
  * wides
  * noballs
  * byes
  * legbyes
  * penalty
  * wicket_type
  * player_dismissed
  * other_wicket_type
  * other_player_dismissed

Most of the fields above should, hopefully, be self-explanatory, but some may
benefit from clarification...

"innings" contains the number of the innings within the match. If a match is
one that would normally have 2 innings, such as a T20 or ODI, then any innings
of more than 2 can be regarded as a super over.

"ball" is a combination of the over and delivery. For example, "0.3" represents
the 3rd ball of the 1st over.

"wides", "noballs", "byes", "legbyes", and "penalty" contain the total of each
particular type of extras, or are blank if not relevant to the delivery.

If a wicket occurred on a delivery then "wicket_type" will contain the method
of dismissal, while "player_dismissed" will indicate who was dismissed. There
is also the, admittedly remote, possibility that a second dismissal can be
recorded on the delivery (such as when a player retires on the same delivery
as another dismissal occurs). In this case "other_wicket_type" will record
the reason, while "other_player_dismissed" will show who was dismissed.

Matches included in this archive
--------------------------------

2026-12-15 - international - T20 - male - 1565662 - Bahrain vs Bhutan
2026-12-15 - international - T20 - male - 1565661 - Maldives vs Bhutan
2026-12-15 - international - T20 - male - 1563764 - Mali vs Gambia
2026-12-15 - international - ODI - male - 1561119 - United Arab Emirates vs Kuwait
2026-12-15 - international - ODI - male - 1561118 - Uganda vs Italy
2026-12-15 - club - BBL - male - 1545499 - Sydney Sixers vs Brisbane Heat
2026-12-14 - international - T20 - male - 1565673 - Cambodia vs Indonesia
2026-12-14 - international - ODI - male - 1561117 - Jersey vs Namibia
2026-12-14 - international - ODI - male - 1561116 - Canada vs Nepal
2026-12-14 - club - ILT - male - 1557472 - Dubai Capitals vs Abu Dhabi Knight Riders
2026-12-13 - international - T20 - male - 1565672 - Cambodia vs Indonesia
2026-12-13 - international - T20 - male - 1565454 - Maldives vs Thailand
2026-12-13 - international - T20 - male - 1563763 - Mali vs Gambia
2026-12-13 - international - T20 - male - 1525669 - Bangladesh vs South Africa
2026-12-13 - international - ODI - male - 1561115 - Italy vs United Arab Emirates
2026-12-13 - international - ODI - male - 1561114 - Uganda vs Kuwait
2026-12-13 - international - ODI - male - 1529235 - India vs Sri Lanka
2026-12-13 - club - ILT - male - 1557471 - Desert Vipers vs Gulf Giants
2026-12-13 - club - ILT - male - 1557470 - MI Emirates vs Dubai Capitals
2026-12-12 - international - T20 - male - 1563762 - Gambia vs Mali
2026-12-12 - international - T20 - male - 1525668 - South Africa vs Bangladesh
2026-12-12 - international - ODI - male - 1561113 - Namibia vs Canada
2026-12-12 - international - ODI - male - 1561112 - Jersey vs Nepal
2026-12-12 - club - ILT - male - 1557469 - Desert Vipers vs Abu Dhabi Knight Riders
2026-12-12 - club - BBL - male - 1545498 - Melbourne Renegades vs Perth Scorchers
2026-12-11 - international - T20 - male - 1565671 - Cambodia vs Indonesia
2026-12-11 - international - T20 - male - 1565670 - Indonesia vs Cambodia
2026-12-11 - international - T20 - male - 1565452 - Bhutan vs Thailand
2026-12-11 - club - ILT - male - 1557468 - MI Emirates vs Sharjah Warriorz
2026-12-10 - international - T20 - male - 1565669 - Cambodia vs Indonesia
2026-12-10 - international - T20 - male - 1525667 - Bangladesh vs South Africa
2026-12-10 - international - ODI - male - 1561111 - Namibia vs Kuwait
2026-12-10 - international - ODI - male - 1561110 - Nepal vs United Arab Emirates
2026-12-10 - club - ILT - male - 1557467 - Gulf Giants vs Dubai Capitals
2026-12-09 - international - Test - male - 1528711 - Australia vs New Zealand
2026-12-09 - international - T20 - male - 1565449 - Thailand vs Bahrain
2026-12-09 - international - T20 - male - 1564828 - Singapore vs Uzbekistan
2026-12-09 - international - ODI - male - 1561109 - Uganda vs Jersey
2026-12-09 - international - ODI - male - 1561108 - Canada vs Italy
2026-12-09 - club - ILT - male - 1557466 - Sharjah Warriorz vs Abu Dhabi Knight Riders
2026-12-07 - club - PKS - male - 1552541 - Central Stags vs Otago Volts
2026-12-07 - club - PKS - male - 1552540 - Northern Districts vs Canterbury
2026-12-07 - club - PKS - male - 1552539 - Auckland Aces vs Wellington Firebirds

Further information
-------------------

You can find all of our currently available data at https://cricsheet.org/

You can contact me via the following methods:
  Email   : stephen@cricsheet.org
  Mastodon: @cricsheet@deeden.co.uk

BEGIN TRANSACTION;CREATE TABLE cars (
         car_id INTEGER PRIMARY KEY AUTOINCREMENT,
         model TEXT,
         price INTEGER
         );INSERT INTO "cars" VALUES(2,'Mercedes',58127);INSERT INTO "cars" VALUES(3,'Skoda',10000);INSERT INTO "cars" VALUES(4,'Volvo',30000);INSERT INTO "cars" VALUES(5,'Bentley',351000);DELETE FROM "sqlite_sequence";INSERT INTO "sqlite_sequence" VALUES('cars',5);COMMIT;
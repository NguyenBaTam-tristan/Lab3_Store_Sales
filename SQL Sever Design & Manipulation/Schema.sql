create table stores (
	store_nbr int primary key,
	city nvarchar(100),
	state nvarchar(100),
	type char(1),
	cluster int,
);

create table oil (
	date date primary key,
	dcoilwtico float
);

create table transactions (
	date date,
	store_nbr int,
	transactions int,
	primary key (date, store_nbr),
	foreign key (store_nbr) references stores(store_nbr)
);

create table holidays_events (
	date date,
	type nvarchar(50),
	locale nvarchar(50),
	locale_name nvarchar(100),
	description nvarchar(255),
	transferred bit,
	primary key (date, locale_name, description)
);

create table train (
	id int primary key,
	date date,
	store_nbr int,
	family nvarchar(100),
	sales float,
	onpromotion int,
	foreign key (store_nbr) references stores(store_nbr)
);

CREATE TABLE test (
    id INT PRIMARY KEY,
    date DATE,
    store_nbr INT,
    family NVARCHAR(100),
    onpromotion INT,
    FOREIGN KEY (store_nbr) REFERENCES stores(store_nbr)
);


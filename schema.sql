drop database blog_website;
CREATE DATABASE IF NOT EXISTS blog_website;
USE blog_website;

create table users(
	user_id  int auto_increment primary key ,
    username varchar(50) unique,
    password_hash varchar(256),
    phone_number_hash int ,
    email_hash varchar(50),
    first_name varchar(50),
    last_name varchar(50),
    createddate timestamp,
    is_admin boolean,
    category varchar(50)  -- public/private
);

create table blog (
	blog_id int auto_increment primary key,
    user_id int,
    blog_name varchar(50),
    content text, -- will see if to make a json object or not 
    createddate timestamp,
    updateddate timestamp,
    blog_tags varchar(50),
    
    foreign key(user_id) references users(user_id) on delete cascade
);

-- this table has the relationship between the sender and the reciever
create table friendship (
	sender_id int,
    receiver_id int,
	constraint fk_sender foreign key(sender_id) references users(user_id) on delete cascade,
    constraint fk_receiver foreign key(receiver_id) references users(user_id) on delete cascade,
    status varchar(50), -- requested, accepted, rejected
    createddate timestamp
);














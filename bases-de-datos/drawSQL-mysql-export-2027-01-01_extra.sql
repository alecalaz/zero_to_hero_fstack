CREATE TABLE `Products`(
    `id` INT NOT NULL,
    `code` VARCHAR(255) NOT NULL,
    `name` VARCHAR(255) NOT NULL,
    `price` DECIMAL(8, 2) NOT NULL,
    `entry_date` DATE NOT NULL,
    `brand` VARCHAR(255) NOT NULL,
    `stock_available` INT NOT NULL,
    PRIMARY KEY(`id`)
);
ALTER TABLE
    `Products` ADD UNIQUE `products_code_unique`(`code`);
CREATE TABLE `Invoices`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `invoice_number` INT NOT NULL,
    `purchase_date` DATE NOT NULL,
    `user_id` INT NOT NULL,
    `total_amount` DECIMAL(8, 2) NOT NULL
);
ALTER TABLE
    `Invoices` ADD UNIQUE `invoices_invoice_number_unique`(`invoice_number`);
CREATE TABLE `Product Per Invoice`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `quantity` INT NOT NULL,
    `total_amount` DECIMAL(8, 2) NOT NULL,
    `product_id` INT NOT NULL,
    `invoice_id` INT NOT NULL
);
CREATE TABLE `Shopping cart`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL
);
ALTER TABLE
    `Shopping cart` ADD UNIQUE `shopping cart_user_id_unique`(`user_id`);
CREATE TABLE `Users`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `email` VARCHAR(255) NOT NULL,
    `full_name` VARCHAR(255) NOT NULL,
    `address` VARCHAR(255) NOT NULL,
    `registration_date` DATE NOT NULL
);
ALTER TABLE
    `Users` ADD UNIQUE `users_email_unique`(`email`);
CREATE TABLE `Product_Cart`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `product_id` INT NOT NULL,
    `cart_id` INT NOT NULL,
    `quantity` INT NOT NULL
);
CREATE TABLE `Reviews`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `product_id` INT NOT NULL,
    `comment` VARCHAR(255) NOT NULL,
    `rating` INT NOT NULL,
    `date` DATE NOT NULL,
    `user_id` INT NOT NULL
);
CREATE TABLE `Payment method`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `method_type` VARCHAR(255) NOT NULL,
    `bank` VARCHAR(255) NULL
);
CREATE TABLE `Payment_invoice`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `payment_method_id` INT NOT NULL,
    `invoice_id` INT NOT NULL,
    `amount` DECIMAL(8, 2) NOT NULL
);
ALTER TABLE
    `Reviews` ADD CONSTRAINT `reviews_user_id_foreign` FOREIGN KEY(`user_id`) REFERENCES `Users`(`id`);
ALTER TABLE
    `Reviews` ADD CONSTRAINT `reviews_product_id_foreign` FOREIGN KEY(`product_id`) REFERENCES `Products`(`id`);
ALTER TABLE
    `Product_Cart` ADD CONSTRAINT `product_cart_product_id_foreign` FOREIGN KEY(`product_id`) REFERENCES `Products`(`id`);
ALTER TABLE
    `Shopping cart` ADD CONSTRAINT `shopping cart_user_id_foreign` FOREIGN KEY(`user_id`) REFERENCES `Users`(`id`);
ALTER TABLE
    `Product Per Invoice` ADD CONSTRAINT `product per invoice_product_id_foreign` FOREIGN KEY(`product_id`) REFERENCES `Products`(`id`);
ALTER TABLE
    `Product_Cart` ADD CONSTRAINT `product_cart_cart_id_foreign` FOREIGN KEY(`cart_id`) REFERENCES `Shopping cart`(`id`);
ALTER TABLE
    `Product Per Invoice` ADD CONSTRAINT `product per invoice_invoice_id_foreign` FOREIGN KEY(`invoice_id`) REFERENCES `Invoices`(`id`);
ALTER TABLE
    `Payment_invoice` ADD CONSTRAINT `payment_invoice_payment_method_id_foreign` FOREIGN KEY(`payment_method_id`) REFERENCES `Payment method`(`id`);
ALTER TABLE
    `Payment_invoice` ADD CONSTRAINT `payment_invoice_invoice_id_foreign` FOREIGN KEY(`invoice_id`) REFERENCES `Invoices`(`id`);
ALTER TABLE
    `Invoices` ADD CONSTRAINT `invoices_user_id_foreign` FOREIGN KEY(`user_id`) REFERENCES `Users`(`id`);
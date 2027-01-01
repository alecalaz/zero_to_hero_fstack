CREATE TABLE `Products`(
    `id` INT NOT NULL,
    `code` VARCHAR(255) NOT NULL,
    `name` VARCHAR(255) NOT NULL,
    `price` DECIMAL(8, 2) NOT NULL,
    `entry_date ` DATE NOT NULL,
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
    `buyer_id` INT NOT NULL,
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
    `buyer_id` INT NOT NULL
);
ALTER TABLE
    `Shopping cart` ADD UNIQUE `shopping cart_buyer_id_unique`(`buyer_id`);
CREATE TABLE `Buyer`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `email` VARCHAR(255) NOT NULL,
    `name` VARCHAR(255) NOT NULL,
    `address` VARCHAR(255) NOT NULL
);
ALTER TABLE
    `Buyer` ADD UNIQUE `buyer_email_unique`(`email`);
CREATE TABLE `Product_Cart`(
    `id` INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `product_id` INT NOT NULL,
    `cart_id` INT NOT NULL,
    `quantity` INT NOT NULL
);
ALTER TABLE
    `Product_Cart` ADD CONSTRAINT `product_cart_product_id_foreign` FOREIGN KEY(`product_id`) REFERENCES `Products`(`id`);
ALTER TABLE
    `Shopping cart` ADD CONSTRAINT `shopping cart_buyer_id_foreign` FOREIGN KEY(`buyer_id`) REFERENCES `Buyer`(`id`);
ALTER TABLE
    `Product Per Invoice` ADD CONSTRAINT `product per invoice_product_id_foreign` FOREIGN KEY(`product_id`) REFERENCES `Products`(`id`);
ALTER TABLE
    `Product_Cart` ADD CONSTRAINT `product_cart_cart_id_foreign` FOREIGN KEY(`cart_id`) REFERENCES `Shopping cart`(`id`);
ALTER TABLE
    `Product Per Invoice` ADD CONSTRAINT `product per invoice_invoice_id_foreign` FOREIGN KEY(`invoice_id`) REFERENCES `Invoices`(`id`);
ALTER TABLE
    `Invoices` ADD CONSTRAINT `invoices_buyer_id_foreign` FOREIGN KEY(`buyer_id`) REFERENCES `Buyer`(`id`);
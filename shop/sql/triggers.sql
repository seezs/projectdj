DELIMITER //
CREATE TRIGGER after_cart_item_insert
AFTER INSERT ON shop_cartitem
FOR EACH ROW
BEGIN
    INSERT INTO user_actions (user_id, action, product_id, action_details, created_at)
    VALUES (
        (SELECT user_id FROM shop_cart WHERE id = NEW.cart_id),
        'add_to_cart',
        NEW.product_id,
        CONCAT('Quantity: ', NEW.quantity),
        NOW()
    );
END//
DELIMITER ;

-- Триггер для логирования создания заказов
DELIMITER //
CREATE TRIGGER after_order_insert
AFTER INSERT ON shop_order
FOR EACH ROW
BEGIN
    INSERT INTO user_actions (user_id, action, product_id, action_details, created_at)
    VALUES (
        NEW.user_id,
        'create_order',
        NULL,
        CONCAT('Order #', NEW.id, ', Total: ', NEW.total_price),
        NOW()
    );
END//
DELIMITER ;
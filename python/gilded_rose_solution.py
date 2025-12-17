# -*- coding: utf-8 -*-

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class GildedRose:
    AGED_BRIE = "Aged Brie"
    BACKSTAGE_PASS = "Backstage passes to a TAFKAL80ETC concert"
    SULFURAS = "Sulfuras, Hand of Ragnaros"
    CONJURED_PREFIX = "Conjured"

    MAX_QUALITY = 50
    MIN_QUALITY = 0

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            self._update_item(item)
        return self.items

    def _update_item(self, item):
        if self._is_sulfuras(item):
            return  # Legendary item: never changes

        if self._is_aged_brie(item):
            self._update_aged_brie(item)
        elif self._is_backstage_pass(item):
            self._update_backstage_pass(item)
        elif self._is_conjured(item):
            self._update_conjured(item)
        else:
            self._update_normal_item(item)

        self._decrement_sell_in(item)

    def _update_aged_brie(self, item):
        """Aged Brie increases in quality as it ages."""
        self._increase_quality(item, 1)
        if self._is_expired(item):
            self._increase_quality(item, 1)

    def _update_backstage_pass(self, item):
        """
        Backstage passes increase in quality as the concert approaches:
        - +1 normally
        - +2 when 10 days or less
        - +3 when 5 days or less
        - drops to 0 after the concert
        """
        if self._is_expired(item):
            item.quality = self.MIN_QUALITY
        elif item.sell_in <= 5:
            self._increase_quality(item, 3)
        elif item.sell_in <= 10:
            self._increase_quality(item, 2)
        else:
            self._increase_quality(item, 1)

    def _update_conjured(self, item):
        """Conjured items degrade twice as fast as normal items."""
        self._decrease_quality(item, 2)
        if self._is_expired(item):
            self._decrease_quality(item, 2)

    def _update_normal_item(self, item):
        """Normal items decrease in quality by 1, or 2 if expired."""
        self._decrease_quality(item, 1)
        if self._is_expired(item):
            self._decrease_quality(item, 1)

    def _increase_quality(self, item, amount):
        item.quality = min(item.quality + amount, self.MAX_QUALITY)

    def _decrease_quality(self, item, amount):
        item.quality = max(item.quality - amount, self.MIN_QUALITY)

    def _decrement_sell_in(self, item):
        item.sell_in -= 1

    def _is_expired(self, item):
        return item.sell_in <= 0

    def _is_aged_brie(self, item):
        return item.name == self.AGED_BRIE

    def _is_backstage_pass(self, item):
        return item.name == self.BACKSTAGE_PASS

    def _is_sulfuras(self, item):
        return item.name == self.SULFURAS

    def _is_conjured(self, item):
        return item.name.startswith(self.CONJURED_PREFIX)

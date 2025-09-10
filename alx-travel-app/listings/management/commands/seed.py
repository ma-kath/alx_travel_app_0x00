import random
from django.core.management.base import BaseCommand
from listings.models import Listing, User
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seed the database with sample listings data'

    def handle(self, *args, **kwargs):
        # Create a host user if none exists
        host, created = User.objects.get_or_create(
            email='host@example.com',
            defaults={
                'first_name': 'Host',
                'last_name': 'User ',
                'password_hash': 'hashedpassword',  # Replace with actual hash if needed
                'role': 'host',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Created host user'))

        # Sample listings data
        sample_listings = [
            {
                'name': 'Cozy Cottage',
                'description': 'A cozy cottage in the countryside.',
                'location': 'Countryside',
                'price_per_night': 75.00,
            },
            {
                'name': 'Modern Apartment',
                'description': 'A modern apartment in the city center.',
                'location': 'City Center',
                'price_per_night': 120.00,
            },
            {
                'name': 'Beach House',
                'description': 'A beautiful beach house with ocean views.',
                'location': 'Beachside',
                'price_per_night': 200.00,
            },
        ]

        for listing_data in sample_listings:
            listing, created = Listing.objects.get_or_create(
                name=listing_data['name'],
                host=host,
                defaults={
                    'description': listing_data['description'],
                    'location': listing_data['location'],
                    'price_per_night': listing_data['price_per_night'],
                    'created_at': timezone.now(),
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created listing: {listing.name}"))
            else:
                self.stdout.write(f"Listing already exists: {listing.name}")

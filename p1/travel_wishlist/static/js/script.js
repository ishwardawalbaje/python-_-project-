// Initialize map
var map = L.map('map').setView([20, 77], 2); // Center India
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {}).addTo(map);

// Function to add markers from Python/Jinja
function addMarkers(places) {
    places.forEach(function(place) {
        var lat = parseFloat(place.latitude);
        var lng = parseFloat(place.longitude);
        if (!isNaN(lat) && !isNaN(lng)) {
            L.marker([lat, lng])
                .bindPopup("<b>" + place.name + "</b><br>" + place.notes)
                .addTo(map);
        }
    });
}

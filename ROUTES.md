# Cricket Platform - URL Routes Reference

All available routes in the Cricket Event Organizer Platform.

## Dashboard Routes (`/`)

- `/` - Home dashboard (admin or viewer based on user role)
- `/login/` - User login page
- `/logout/` - User logout
- `/match-viewer/` - Match viewer with filtering

## Teams Routes (`/teams/`)

- `/teams/` - List all teams
- `/teams/create/` - Create a new team
- `/teams/<id>/edit/` - Edit a team
- `/teams/<id>/delete/` - Delete a team
- `/teams/players/` - List all players
- `/teams/players/create/` - Create a new player
- `/teams/players/team/<team_id>/` - List players by team
- `/teams/players/<id>/edit/` - Edit a player
- `/teams/players/<id>/delete/` - Delete a player

## Fixtures Routes (`/fixtures/`)

- `/fixtures/` - List all fixtures
- `/fixtures/create/` - Create a new fixture
- `/fixtures/auto-generate/` - Auto-generate fixtures for all teams
- `/fixtures/<id>/edit/` - Edit a fixture
- `/fixtures/<id>/delete/` - Delete a fixture

## Matches Routes (`/matches/`)

- `/matches/` - List all match results
- `/matches/create/` - Create a new match result
- `/matches/create/fixture/<fixture_id>/` - Create match result from fixture
- `/matches/points-table/` - View live points table
- `/matches/<id>/` - View match details
- `/matches/<id>/edit/` - Edit a match result
- `/matches/<id>/delete/` - Delete a match result

## Admin Routes

- `/admin/` - Django admin panel

## URL Name Patterns

All routes can be referenced in templates using Django's `{% url %}` tag:

```django
{% url 'dashboard:home' %}
{% url 'teams:team_list' %}
{% url 'teams:team_edit' team.pk %}
{% url 'fixtures:fixture_create' %}
{% url 'matches:match_detail' match.pk %}
{% url 'matches:points_table' %}
```

## Route Ordering

Routes are ordered with specific paths first, followed by parameterized paths to avoid conflicts:
- Specific routes (e.g., `create/`, `points-table/`) come before parameterized routes (e.g., `<int:pk>/`)
- This ensures proper URL matching


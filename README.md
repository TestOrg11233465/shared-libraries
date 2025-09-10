# Shared Libraries

Common libraries and utilities used across organization projects.

## Packages

### Python Package (`python/orglib`)

Shared Python utilities for backend services.

**Features:**
- Authentication and JWT handling
- Database connection management
- Common utilities and helpers
- Configuration management

**Installation:**
```bash
pip install -e ./python
```

**Usage:**
```python
from orglib import AuthManager, Logger

auth = AuthManager(secret_key="your-secret")
token = auth.create_access_token({"user_id": 123})
```

### JavaScript/TypeScript Package (`javascript/`)

Shared TypeScript utilities for frontend applications.

**Features:**
- Authentication service
- API client utilities
- Common types and interfaces
- Logging utilities

**Installation:**
```bash
npm install @testorg11233465/shared-lib
```

**Usage:**
```typescript
import { AuthService, ApiClient } from '@testorg11233465/shared-lib';

const auth = new AuthService('https://api.example.com');
await auth.login({ username: 'user', password: 'pass' });
```

## Development

### Python Package

```bash
cd python/
pip install -e .
python -m pytest tests/
```

### JavaScript Package

```bash
cd javascript/
npm install
npm run build
npm test
```

## Publishing

### Python Package

```bash
cd python/
python setup.py sdist bdist_wheel
twine upload dist/*
```

### JavaScript Package

```bash
cd javascript/
npm publish
```

## Contributing

1. Add new utilities to the appropriate package
2. Include comprehensive tests
3. Update documentation
4. Bump version numbers
5. Submit pull request

## License

MIT License

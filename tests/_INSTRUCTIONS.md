# Tests Directory - End-to-End and Integration Tests

This directory contains comprehensive testing infrastructure for the YieldScout AI platform.

## Purpose
- End-to-end testing of complete user workflows
- Integration testing of API endpoints
- Performance and load testing
- Test utilities and fixtures

## Structure
```
tests/
├── e2e/              # End-to-end tests (Playwright)
├── integration/      # API integration tests
├── performance/      # Load and performance tests
├── fixtures/         # Test data and fixtures
└── utils/            # Test utilities and helpers
```

## Test Categories to Implement
- **E2E Tests**: Complete user journeys (property search → underwriting → memo)
- **Integration Tests**: API endpoint testing with test database
- **Performance Tests**: Load testing for 10K concurrent users
- **Security Tests**: Authentication and authorization testing
- **Real Estate Tests**: Domain-specific calculation validation

## Guidelines
- Use Playwright for E2E testing
- Implement comprehensive API testing
- Include performance benchmarks
- Test real estate calculations for accuracy
- Ensure proper test data isolation

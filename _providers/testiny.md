---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Testiny Agentic Access
  operation_count: 43
  slug: testiny-agentic-access
  summary_line: 43 operations · 24 acting
api_count: 1
apis:
- baseURL: https://app.testiny.io/api/v1
  baseurl_source: declared
  description: Automated test cases and test runs submitted from CI/CD.
  name: Testiny Automation API
  slug: testiny-automation-api
- baseURL: https://app.testiny.io/api/v1
  baseurl_source: declared
  description: Top-level containers for test cases, plans, and runs.
  name: Testiny Projects API
  slug: testiny-projects-api
- baseURL: https://app.testiny.io/api/v1
  baseurl_source: declared
  description: Manual and automated test cases, folders, and saved queries.
  name: Testiny Test Cases API
  slug: testiny-test-cases-api
- baseURL: https://app.testiny.io/api/v1
  baseurl_source: declared
  description: Curated selections of test cases executed as runs.
  name: Testiny Test Plans API
  slug: testiny-test-plans-api
- baseURL: https://app.testiny.io/api/v1
  baseurl_source: declared
  description: Executions of test cases with recorded results.
  name: Testiny Test Runs API
  slug: testiny-test-runs-api
artifact_total: 18
collections:
- collection_type: open
  name: Testiny Automation API
  slug: open-testiny-automation-api
- collection_type: open
  name: Testiny Automation Projects API
  slug: open-testiny-projects-api
- collection_type: open
  name: Testiny Automation Test Cases API
  slug: open-testiny-test-cases-api
- collection_type: open
  name: Testiny Automation Test Plans API
  slug: open-testiny-test-plans-api
- collection_type: open
  name: Testiny Automation Test Runs API
  slug: open-testiny-test-runs-api
- collection_type: open
  name: Testiny API
  slug: open-testiny
common:
- group: other
  href: https://artifacts.apis.io/testiny/capabilities/testiny-capability-edges.yml
  title: Testiny Business Capability Map
  type: CapabilityMap
  url: capabilities/testiny-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/testiny/agentic-access/testiny-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/testiny-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/testiny/security/testiny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testiny-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/testiny/authentication/testiny-authentication.yml
  title: ''
  type: Authentication
  url: authentication/testiny-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/testiny
- group: company
  title: ''
  type: Website
  url: https://www.testiny.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.testiny.io/docs/
- group: start
  title: ''
  type: SignUp
  url: https://app.testiny.io/
- group: commercial
  href: https://artifacts.apis.io/testiny/plans/testiny-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testiny-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.testiny.io/pricing/
- group: operate
  href: https://artifacts.apis.io/testiny/rate-limits/testiny-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/testiny-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/testiny/finops/testiny-finops.yml
  title: ''
  type: FinOps
  url: finops/testiny-finops.yml
created: '2026-07-11'
description: Testiny is a modern test management platform for QA teams that keeps manual and automated test cases, test plans, test runs, and results in a single place, with reporting and integrations for Jira, GitLab, and GitHub. Everything in the product is backed by a documented REST API (base https://app.testiny.io/api/v1, authenticated with an X-Api-Key header) that exposes projects, test cases, test case folders, test plans, test runs, and automated test runs and results over a consistent CRUD/find/bulk/mapping pattern. Testiny publishes an OpenAPI schema at https://app.testiny.io/api/v1/swagger.json, ships a CLI and npm package (@testiny/cli), and offers an HTTP MCP server so AI assistants can manage test cases, runs, and results. Testiny is available as a hosted cloud service and, for Custom Enterprise, as self-hosted Testiny Server.
finops:
- has_sources: true
  method: generated
  name: Testiny Finops
  primary_unit: ''
  service_category: Software Testing and Quality Assurance
  slug: testiny-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/testiny.png
layout: provider
modified: '2026-07-11'
name: Testiny
nav: Providers
network: true
overview: 'Testiny publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Automation API, Projects API, Test Cases API, and 2 more. Tagged areas include Test Runs, Test Management, QA, Test Cases, and Test Automation.


  The Testiny catalog on APIs.io includes 1 Spectral governance ruleset.


  Testiny''s developer surface includes authentication, documentation, signup flow, pricing, and 8 more developer resources.'
plans:
- name: Testiny Plans Pricing
  plan_count: 5
  slug: testiny-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Testiny Rate Limits
  slug: testiny-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Testiny API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: testiny-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 51.7
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/testiny/testiny-2026-09-02T163228.png
security:
- kind: authentication
  name: Testiny Authentication
  slug: testiny-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Testiny Domain Security
  slug: testiny-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: testiny
tags:
- Test Runs
- Test Management
- QA
- Test Cases
- Test Automation
- Quality Assurance
- Testing
website: https://www.testiny.io
---

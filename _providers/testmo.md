---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    pagination_ratio: na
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Testmo Agentic Access
  operation_count: 23
  slug: testmo-agentic-access
  summary_line: 23 operations · 7 acting
api_count: 1
apis:
- baseURL: https://{instance}.testmo.net/api/v1
  baseurl_source: declared
  description: Automation runs submitted from CI/CD, with aggregated statistics.
  name: Testmo Automation Runs API
  slug: testmo-automation-runs-api
- baseURL: https://{instance}.testmo.net/api/v1
  baseurl_source: declared
  description: Automation sources grouping runs, with aggregated metrics.
  name: Testmo Automation Sources API
  slug: testmo-automation-sources-api
- baseURL: https://{instance}.testmo.net/api/v1
  baseurl_source: declared
  description: Milestones and their linked run and session statistics.
  name: Testmo Milestones API
  slug: testmo-milestones-api
- baseURL: https://{instance}.testmo.net/api/v1
  baseurl_source: declared
  description: Top-level projects that contain runs, sessions, milestones, and cases.
  name: Testmo Projects API
  slug: testmo-projects-api
- baseURL: https://{instance}.testmo.net/api/v1
  baseurl_source: declared
  description: Exploratory test sessions and session note statistics.
  name: Testmo Sessions API
  slug: testmo-sessions-api
- baseURL: https://{instance}.testmo.net/api/v1
  baseurl_source: declared
  description: Beta read/write API for cases, folders, and attachments.
  name: Testmo Test Case Management API
  slug: testmo-test-case-management-api
- baseURL: https://{instance}.testmo.net/api/v1
  baseurl_source: declared
  description: Manual test runs and their individual results.
  name: Testmo Test Runs API
  slug: testmo-test-runs-api
artifact_total: 22
collections:
- collection_type: open
  name: Testmo REST Automation Runs API
  slug: open-testmo-automation-runs-api
- collection_type: open
  name: Testmo REST Automation Runs Automation Sources API
  slug: open-testmo-automation-sources-api
- collection_type: open
  name: Testmo REST Automation Runs Milestones API
  slug: open-testmo-milestones-api
- collection_type: open
  name: Testmo REST Automation Runs Projects API
  slug: open-testmo-projects-api
- collection_type: open
  name: Testmo REST Automation Runs Sessions API
  slug: open-testmo-sessions-api
- collection_type: open
  name: Testmo REST Automation Runs Test Case Management API
  slug: open-testmo-test-case-management-api
- collection_type: open
  name: Testmo REST Automation Runs Test Runs API
  slug: open-testmo-test-runs-api
- collection_type: open
  name: Testmo REST API
  slug: open-testmo
common:
- group: auth
  href: https://artifacts.apis.io/testmo/security/testmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testmo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/testmo/capabilities/testmo-capability-edges.yml
  title: Testmo Business Capability Map
  type: CapabilityMap
  url: capabilities/testmo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/testmo/agentic-access/testmo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/testmo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/testmo/authentication/testmo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/testmo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/testmo
- group: company
  title: ''
  type: Website
  url: https://www.testmo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.testmo.com/
- group: commercial
  href: https://artifacts.apis.io/testmo/plans/testmo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testmo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/testmo/rate-limits/testmo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/testmo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/testmo/finops/testmo-finops.yml
  title: ''
  type: FinOps
  url: finops/testmo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.testmo.com/blog/
created: '2026-07-11'
description: Testmo is a unified test management platform that brings manual test cases, test automation, and exploratory testing together in one tool, with reporting, milestones, and issue-tracker and CI integrations. Testmo exposes a documented REST API (per-instance base https://{instance}.testmo.net/api/v1, Bearer API-token auth) that reads projects, test runs, run results, automation runs, automation sources, exploratory sessions, and milestones for custom analytics, reporting, and integrations - plus a beta test case management API and a CLI (@testmo/testmo-cli) that submits automation results from CI/CD pipelines.
finops:
- has_sources: true
  method: generated
  name: Testmo Finops
  primary_unit: ''
  service_category: Software as a Service - Test Management
  slug: testmo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/testmo.png
layout: provider
modified: '2026-07-11'
name: Testmo
nav: Providers
network: true
overview: 'Testmo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Automation Runs API, Automation Sources API, Milestones API, and 4 more. Tagged areas include Test Runs, Test Management, Test Automation, QA, and Exploratory Testing.


  The Testmo catalog on APIs.io includes 1 Spectral governance ruleset.


  Testmo''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Testmo Plans Pricing
  plan_count: 4
  slug: testmo-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Testmo Rate Limits
  slug: testmo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Testmo API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: testmo-rules
score:
  band: thin
  composite: 29.8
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
    base: 31.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.9
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/testmo/testmo-2026-09-02T163235.png
security:
- kind: authentication
  name: Testmo Authentication
  slug: testmo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Testmo Domain Security
  slug: testmo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: testmo
tags:
- Test Runs
- Test Management
- Test Automation
- QA
- Exploratory Testing
- CI/CD
- Quality Assurance
- Developer Tools
website: https://www.testmo.com/
---

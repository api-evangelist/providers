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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Liberty Agentic Access
  operation_count: 11
  slug: open-liberty-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://localhost:9443
  baseurl_source: spec
  description: Server configuration management via Admin REST Connector.
  name: Open Liberty Configuration API
  slug: open-liberty-configuration-api
- baseURL: https://localhost:9443
  baseurl_source: spec
  description: MicroProfile Health check endpoints.
  name: Open Liberty Health API
  slug: open-liberty-health-api
- baseURL: https://localhost:9443
  baseurl_source: spec
  description: MicroProfile Metrics endpoints.
  name: Open Liberty Metrics API
  slug: open-liberty-metrics-api
artifact_total: 15
collections:
- collection_type: open
  name: Open Liberty Admin REST API
  slug: open-open-liberty-admin
- collection_type: open
  name: Open Liberty Admin REST Configuration API
  slug: open-open-liberty-configuration-api
- collection_type: open
  name: Open Liberty Admin REST Configuration Health API
  slug: open-open-liberty-health-api
- collection_type: open
  name: Open Liberty Admin REST Configuration Metrics API
  slug: open-open-liberty-metrics-api
common:
- group: commercial
  href: https://artifacts.apis.io/open-liberty/plans/open-liberty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-liberty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-liberty/rate-limits/open-liberty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-liberty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-liberty/finops/open-liberty-finops.yml
  title: ''
  type: FinOps
  url: finops/open-liberty-finops.yml
- group: agent
  href: https://artifacts.apis.io/open-liberty/agentic-access/open-liberty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-liberty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-liberty/security/open-liberty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-liberty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/open-liberty/authentication/open-liberty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-liberty-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://openliberty.io/
- group: docs
  title: ''
  type: Documentation
  url: https://openliberty.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://openliberty.io/start/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenLiberty
- group: company
  title: ''
  type: Blog
  url: https://openliberty.io/blog/
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://openliberty.io/blog/2026/09/08/26.0.0.9.html
created: '2026-03-26'
description: Open Liberty is a lightweight, open source Java application server from IBM for building cloud-native microservices and applications with full support for Jakarta EE and MicroProfile.
finops:
- has_sources: false
  method: generated
  name: Open Liberty Finops
  primary_unit: request
  service_category: API
  slug: open-liberty-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-liberty.png
json_schemas:
- name: Open Liberty Server Configuration
  property_count: 1
  slug: server-config
layout: provider
modified: '2026-09-13'
name: Open Liberty
nav: Providers
network: true
overview: 'Open Liberty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Configuration API, Health API, and Metrics API. Tagged areas include Application Server, Cloud-Native, IBM, Jakarta EE, and Java.


  The Open Liberty catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Liberty''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 8 more developer resources.'
plans:
- name: Open Liberty Plans Pricing
  plan_count: 3
  slug: open-liberty-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Open Liberty Rate Limits
  slug: open-liberty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Open Liberty — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: open-liberty-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 28.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.7
    catalog_earned_first_party: 0.0
    catalog_gap: 73.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 50.2
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 27.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/open-liberty/open-liberty-2026-06-20T190837.png
security:
- kind: authentication
  name: Open Liberty Authentication
  slug: open-liberty-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Open Liberty Domain Security
  slug: open-liberty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-liberty
tags:
- Application Server
- Cloud-Native
- IBM
- Jakarta EE
- Java
- Micro Profile
- Microservices
website: https://openliberty.io/
---

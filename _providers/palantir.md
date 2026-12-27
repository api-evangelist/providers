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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Palantir Agentic Access
  operation_count: 3
  slug: palantir-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Palantir Foundry API provides programmatic access to data integration, transformation, and analysis workflows within the Palantir Foundry platform. The v2 API uses OAuth 2.0 and JSON, with endpoints o
  name: Palantir Foundry API
  slug: palantir-foundry-api
- baseURL_template: https://{hostname}/api/v2
  baseurl_source: spec_template
  description: The Admin - Groups API from Palantir — 1 operation(s) for admin - groups.
  name: Palantir Admin - Groups API
  slug: palantir-admin-groups-api
- baseURL_template: https://{hostname}/api/v2
  baseurl_source: spec_template
  description: The Admin - Users API from Palantir — 1 operation(s) for admin - users.
  name: Palantir Admin - Users API
  slug: palantir-admin-users-api
- baseURL_template: https://{hostname}/api/v2
  baseurl_source: spec_template
  description: The Datasets API from Palantir — 1 operation(s) for datasets.
  name: Palantir Datasets API
  slug: palantir-datasets-api
artifact_total: 16
collections:
- collection_type: open
  name: Palantir Foundry API v2 Admin - Groups API
  slug: open-palantir-admin-groups-api
- collection_type: open
  name: Palantir Foundry API v2 Admin - Groups Admin - Users API
  slug: open-palantir-admin-users-api
- collection_type: open
  name: Palantir Foundry API v2 Admin - Groups Datasets API
  slug: open-palantir-datasets-api
- collection_type: open
  name: Palantir Foundry API v2
  slug: open-palantir
common:
- group: commercial
  href: https://artifacts.apis.io/palantir/plans/palantir-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/palantir-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/palantir/rate-limits/palantir-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/palantir-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/palantir/finops/palantir-finops.yml
  title: ''
  type: FinOps
  url: finops/palantir-finops.yml
- group: agent
  href: https://artifacts.apis.io/palantir/agentic-access/palantir-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/palantir-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/palantir/security/palantir-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/palantir-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/palantir/security/palantir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palantir-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/palantir/authentication/palantir-authentication.yml
  title: ''
  type: Authentication
  url: authentication/palantir-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/palantir
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/palantir-technologies
- group: start
  title: ''
  type: Portal
  url: https://www.palantir.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.palantir.com/docs/foundry/
- group: company
  title: ''
  type: Website
  url: https://www.palantir.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.palantir.com/privacy-and-security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.palantir.com/terms-of-service/
- group: company
  title: ''
  type: Blog
  url: https://blog.palantir.com/feed
created: '2025-03-01'
description: Palantir is a data analytics company providing software platforms for organizations to integrate, analyze, and visualize data. Palantir Foundry and AIP provide REST APIs for data workflows, AI operations, ontology management, orchestration, and decision-making across enterprise and government use cases.
finops:
- has_sources: false
  method: generated
  name: Palantir Finops
  primary_unit: request
  service_category: API
  slug: palantir-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/palantir.png
layout: provider
modified: '2026-04-28'
name: Palantir
nav: Providers
network: true
overview: 'Palantir publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Admin - Groups API, Admin - Users API, Datasets API, and 1 more. Tagged areas include AI Platform, Data Analytics, Enterprise, and Government.


  The Palantir catalog on APIs.io includes 1 Spectral governance ruleset.


  Palantir''s developer surface includes authentication, developer portal, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Palantir Plans Pricing
  plan_count: 3
  slug: palantir-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Palantir Rate Limits
  slug: palantir-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Palantir API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: palantir-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 13.3
      score: 21.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/palantir/palantir-2026-06-20T191326.png
security:
- kind: authentication
  name: Palantir Authentication
  slug: palantir-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Palantir Domain Security
  slug: palantir-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Palantir Vulnerability Disclosure
  slug: palantir-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: palantir
tags:
- AI Platform
- Data Analytics
- Enterprise
- Government
website: https://www.palantir.com/
---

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
- acting_count: 6
  human_in_the_loop: 0
  name: Terapi Agentic Access
  operation_count: 12
  slug: terapi-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.terapi.dev
  baseurl_source: spec
  description: Trigger actions on connected third-party services
  name: Terapi Actions API
  slug: terapi-actions-api
- baseURL: https://api.terapi.dev
  baseurl_source: spec
  description: Manage authentication and token refresh for integrations
  name: Terapi Authentication API
  slug: terapi-authentication-api
- baseURL: https://api.terapi.dev
  baseurl_source: spec
  description: Manage end-user connections to third-party integrations
  name: Terapi Connections API
  slug: terapi-connections-api
- baseURL: https://api.terapi.dev
  baseurl_source: spec
  description: Manage available integration configurations
  name: Terapi Integrations API
  slug: terapi-integrations-api
- baseURL: https://api.terapi.dev
  baseurl_source: spec
  description: Trigger and manage data synchronization between services
  name: Terapi Sync API
  slug: terapi-sync-api
artifact_total: 24
collections:
- collection_type: open
  name: Terapi Actions API
  slug: open-terapi-actions-api
- collection_type: open
  name: Terapi Actions Authentication API
  slug: open-terapi-authentication-api
- collection_type: open
  name: Terapi Actions Connections API
  slug: open-terapi-connections-api
- collection_type: open
  name: Terapi Actions Integrations API
  slug: open-terapi-integrations-api
- collection_type: open
  name: Terapi Actions Sync API
  slug: open-terapi-sync-api
- collection_type: open
  name: Terapi API
  slug: open-terapi
common:
- group: commercial
  href: https://artifacts.apis.io/terapi/plans/terapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/terapi/rate-limits/terapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/terapi/finops/terapi-finops.yml
  title: ''
  type: FinOps
  url: finops/terapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/terapi/agentic-access/terapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/terapi/security/terapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/terapi/authentication/terapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://terapi.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.terapi.dev
- group: build
  title: ''
  type: GitHub
  url: https://github.com/terapi-dev
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/terapi/refs/heads/main/openapi/terapi-openapi.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/terapi/refs/heads/main/vocabulary/terapi-vocabulary.yml
created: '2026-03-27'
description: Terapi is an open-source embedded integration platform for building native product integrations. It provides a self-hosted iPaaS with pre-built connectors, authentication management, unified APIs, and workflow automation for SaaS products needing to offer native third-party integrations to their customers.
examples:
- key_count: 4
  name: Terapi List Connections Example
  slug: terapi-list-connections-example
- key_count: 4
  name: Terapi Trigger Action Example
  slug: terapi-trigger-action-example
finops:
- has_sources: false
  method: generated
  name: Terapi Finops
  primary_unit: request
  service_category: API
  slug: terapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terapi.png
json_schemas:
- name: Terapi Integration Connection
  property_count: 7
  slug: terapi-connection
json_structures:
- name: Terapi Connection Structure
  property_count: 0
  slug: terapi-connection-structure
jsonld:
- class_count: 5
  name: Terapi Context
  property_count: 21
  slug: terapi-context
layout: provider
modified: '2026-05-19'
name: Terapi
nav: Providers
network: true
overview: 'Terapi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Actions API, Authentication API, Connections API, and 2 more. Tagged areas include Authentication, Connectors, Embedded iPaaS, Integration, and Native Integrations.


  The Terapi catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Terapi''s developer surface includes authentication, documentation, GitHub presence, and 8 more developer resources.'
plans:
- name: Terapi Plans Pricing
  plan_count: 3
  slug: terapi-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Terapi Rate Limits
  slug: terapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Terapi — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: terapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Terapi API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 12
  slug: terapi-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.79
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.5
    developer_ergonomics: 22.1
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Terapi Authentication
  slug: terapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Terapi Domain Security
  slug: terapi-domain-security
  summary_line: DMARC
slug: terapi
tags:
- Authentication
- Connectors
- Embedded iPaaS
- Integration
- Native Integrations
- Open Source
- Workflow Automation
website: https://terapi.dev
---

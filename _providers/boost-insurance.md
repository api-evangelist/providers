---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Boost Insurance Agentic Access
  operation_count: 4
  slug: boost-insurance-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.insurtech.dev
  baseurl_source: declared
  description: The Authentication API from Boost Insurance — 1 operation(s) for authentication.
  name: Boost Insurance Authentication API
  slug: boost-insurance-authentication-api
- baseURL: https://api.insurtech.dev
  baseurl_source: declared
  description: The Claims API from Boost Insurance — 1 operation(s) for claims.
  name: Boost Insurance Claims API
  slug: boost-insurance-claims-api
- baseURL: https://api.insurtech.dev
  baseurl_source: declared
  description: The Policies API from Boost Insurance — 1 operation(s) for policies.
  name: Boost Insurance Policies API
  slug: boost-insurance-policies-api
- baseURL: https://api.insurtech.dev
  baseurl_source: declared
  description: The Quotes API from Boost Insurance — 1 operation(s) for quotes.
  name: Boost Insurance Quotes API
  slug: boost-insurance-quotes-api
artifact_total: 17
collections:
- collection_type: open
  name: Boost Insurance Authentication API
  slug: open-boost-insurance-authentication-api
- collection_type: open
  name: Boost Insurance Authentication Claims API
  slug: open-boost-insurance-claims-api
- collection_type: open
  name: Boost Insurance Authentication Policies API
  slug: open-boost-insurance-policies-api
- collection_type: open
  name: Boost Insurance Authentication Quotes API
  slug: open-boost-insurance-quotes-api
- collection_type: open
  name: Boost Insurance API
  slug: open-boost-insurance
common:
- group: company
  title: ''
  type: Blog
  url: https://boostinsurance.com/blog/
- group: other
  href: https://artifacts.apis.io/boost-insurance/capabilities/boost-insurance-capability-edges.yml
  title: Boost Insurance Business Capability Map
  type: CapabilityMap
  url: capabilities/boost-insurance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/boost-insurance/agentic-access/boost-insurance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boost-insurance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/boost-insurance/security/boost-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boost-insurance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/boost-insurance/authentication/boost-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boost-insurance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/boost-insurance/scopes/boost-insurance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boost-insurance-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boostinsurance
- group: company
  title: ''
  type: Website
  url: https://www.boostinsurance.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.boostinsurance.com/docs
- group: commercial
  href: https://artifacts.apis.io/boost-insurance/plans/boost-insurance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boost-insurance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/boost-insurance/rate-limits/boost-insurance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boost-insurance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boost-insurance/finops/boost-insurance-finops.yml
  title: ''
  type: FinOps
  url: finops/boost-insurance-finops.yml
created: '2026-06-25'
description: Boost Insurance is an insurance-as-a-service / embedded-insurance infrastructure platform that packages compliance, capital, and technology into a turnkey, white-labeled program accessible through a modern RESTful API. The Boost Policy Admin System (PAS) lets partners quote, bind, issue, endorse, cancel, and manage claims for admitted and surplus-lines products using JSON over OAuth 2.0.
finops:
- has_sources: true
  method: generated
  name: Boost Insurance Finops
  primary_unit: ''
  service_category: Insurance
  slug: boost-insurance-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boost-insurance.png
layout: provider
modified: '2026-10-06'
name: Boost Insurance
nav: Providers
network: true
overview: 'Boost Insurance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Claims API, Policies API, and 1 more. Tagged areas include Insurance, Embedded Insurance, Insurance As A Service, Policy Administration, and Claims.


  The Boost Insurance catalog on APIs.io includes 1 Spectral governance ruleset.


  Boost Insurance''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Boost Insurance Plans Pricing
  plan_count: 1
  slug: boost-insurance-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Boost Insurance Rate Limits
  slug: boost-insurance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Boost Insurance API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: boost-insurance-rules
scopes:
- name: Boost Insurance Scopes
  scope_count: 0
  slug: boost-insurance-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.35
      facet: regulatory
      mean: 16.6
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/boost-insurance/boost-insurance-2026-07-25T203625.png
security:
- kind: authentication
  name: Boost Insurance Authentication
  slug: boost-insurance-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Boost Insurance Domain Security
  slug: boost-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boost-insurance
tags:
- Insurance
- Embedded Insurance
- Insurance As A Service
- Policy Administration
- Claims
website: https://www.boostinsurance.com
---

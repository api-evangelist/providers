---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: eSIM Go Agentic Access
  operation_count: 22
  slug: esimgo-agentic-access
  summary_line: 22 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.esim-go.com/v2.4
  baseurl_source: declared
  description: Browse data bundles available to your organisation.
  name: eSIM Go Catalogue API
  slug: esimgo-catalogue-api
- baseURL: https://api.esim-go.com/v2.4
  baseurl_source: declared
  description: Manage eSIMs, bundle assignments, and install details.
  name: eSIM Go eSIMs API
  slug: esimgo-esims-api
- baseURL: https://api.esim-go.com/v2.4
  baseurl_source: declared
  description: View and refund unassigned bundle inventory.
  name: eSIM Go Inventory API
  slug: esimgo-inventory-api
- baseURL: https://api.esim-go.com/v2.4
  baseurl_source: declared
  description: Per-country network coverage data.
  name: eSIM Go Networks API
  slug: esimgo-networks-api
- baseURL: https://api.esim-go.com/v2.4
  baseurl_source: declared
  description: Validate, place, and retrieve bundle orders.
  name: eSIM Go Orders API
  slug: esimgo-orders-api
- baseURL: https://api.esim-go.com/v2.4
  baseurl_source: declared
  description: Organisation account details and balance.
  name: eSIM Go Organisation API
  slug: esimgo-organisation-api
artifact_total: 20
collections:
- collection_type: open
  name: eSIM Go Catalogue API
  slug: open-esimgo-catalogue-api
- collection_type: open
  name: eSIM Go Catalogue eSIMs API
  slug: open-esimgo-esims-api
- collection_type: open
  name: eSIM Go Catalogue Inventory API
  slug: open-esimgo-inventory-api
- collection_type: open
  name: eSIM Go Catalogue Networks API
  slug: open-esimgo-networks-api
- collection_type: open
  name: eSIM Go Catalogue Orders API
  slug: open-esimgo-orders-api
- collection_type: open
  name: eSIM Go Catalogue Organisation API
  slug: open-esimgo-organisation-api
- collection_type: open
  name: eSIM Go API
  slug: open-esimgo
common:
- group: other
  href: https://artifacts.apis.io/esimgo/capabilities/esimgo-capability-edges.yml
  title: eSIM Go Business Capability Map
  type: CapabilityMap
  url: capabilities/esimgo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/esimgo/agentic-access/esimgo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/esimgo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/esimgo/security/esimgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esimgo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/esimgo/authentication/esimgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esimgo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/esim-go
- group: company
  title: ''
  type: Website
  url: https://www.esim-go.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.esim-go.com
- group: commercial
  href: https://artifacts.apis.io/esimgo/plans/esimgo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/esimgo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/esimgo/rate-limits/esimgo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/esimgo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/esimgo/finops/esimgo-finops.yml
  title: ''
  type: FinOps
  url: finops/esimgo-finops.yml
created: '2026-06-21'
description: eSIM Go is an eSIM connectivity and travel-data platform that lets resellers and brands launch their own eSIM products. Its REST API aggregates tier-1 telecom services across 190+ countries, exposing a data-bundle catalogue, order placement, eSIM assignment, install/QR provisioning, inventory, network coverage, and usage webhooks.
finops:
- has_sources: true
  method: generated
  name: eSIM Go Finops
  primary_unit: ''
  service_category: Telecommunications
  slug: esimgo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/esimgo.png
layout: provider
modified: '2026-06-21'
name: eSIM Go
nav: Providers
network: true
overview: 'eSIM Go publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Catalogue API, eSIMs API, Inventory API, and 3 more. Tagged areas include eSIM, Connectivity, Travel Data, Telecommunications, and Mobile.


  The eSIM Go catalog on APIs.io includes 1 Spectral governance ruleset.


  eSIM Go''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: eSIM Go Plans Pricing
  plan_count: 4
  slug: esimgo-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: eSIM Go Rate Limits
  slug: esimgo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: eSIM Go API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: esimgo-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.85
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/esimgo/esimgo-2026-07-25T213621.png
security:
- kind: authentication
  name: eSIM Go Authentication
  slug: esimgo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: eSIM Go Domain Security
  slug: esimgo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esimgo
tags:
- eSIM
- Connectivity
- Travel Data
- Telecommunications
- Mobile
website: https://www.esim-go.com
---

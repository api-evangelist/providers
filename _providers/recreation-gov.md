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
    error_semantics: false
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Recreation.gov Agentic Access
  operation_count: 25
  slug: recreation-gov-agentic-access
  summary_line: 25 operations
api_count: 1
apis:
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Activities API from Recreation.gov — 2 operation(s) for activities.
  name: Recreation.gov Activities API
  slug: recreation-gov-activities-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Campsites API from Recreation.gov — 2 operation(s) for campsites.
  name: Recreation.gov Campsites API
  slug: recreation-gov-campsites-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Events API from Recreation.gov — 2 operation(s) for events.
  name: Recreation.gov Events API
  slug: recreation-gov-events-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Facilities API from Recreation.gov — 6 operation(s) for facilities.
  name: Recreation.gov Facilities API
  slug: recreation-gov-facilities-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Links API from Recreation.gov — 1 operation(s) for links.
  name: Recreation.gov Links API
  slug: recreation-gov-links-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Media API from Recreation.gov — 1 operation(s) for media.
  name: Recreation.gov Media API
  slug: recreation-gov-media-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Organizations API from Recreation.gov — 2 operation(s) for organizations.
  name: Recreation.gov Organizations API
  slug: recreation-gov-organizations-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Permitentrances API from Recreation.gov — 2 operation(s) for permitentrances.
  name: Recreation.gov Permitentrances API
  slug: recreation-gov-permitentrances-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Recareas API from Recreation.gov — 5 operation(s) for recareas.
  name: Recreation.gov Recareas API
  slug: recreation-gov-recareas-api
- baseURL: https://ridb.recreation.gov/api/v1
  baseurl_source: declared
  description: The Tours API from Recreation.gov — 2 operation(s) for tours.
  name: Recreation.gov Tours API
  slug: recreation-gov-tours-api
artifact_total: 29
collections:
- collection_type: open
  name: Recreation Information Database (RIDB) Activities API
  slug: open-recreation-gov-activities-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Campsites API
  slug: open-recreation-gov-campsites-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Events API
  slug: open-recreation-gov-events-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Facilities API
  slug: open-recreation-gov-facilities-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Links API
  slug: open-recreation-gov-links-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Media API
  slug: open-recreation-gov-media-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Organizations API
  slug: open-recreation-gov-organizations-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Permitentrances API
  slug: open-recreation-gov-permitentrances-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Recareas API
  slug: open-recreation-gov-recareas-api
- collection_type: open
  name: Recreation Information Database (RIDB) Activities Tours API
  slug: open-recreation-gov-tours-api
- collection_type: open
  name: Recreation Information Database (RIDB) API
  slug: open-recreation-gov
common:
- group: commercial
  href: https://artifacts.apis.io/recreation-gov/plans/recreation-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recreation-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/recreation-gov/rate-limits/recreation-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recreation-gov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recreation-gov/finops/recreation-gov-finops.yml
  title: ''
  type: FinOps
  url: finops/recreation-gov-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.recreation.gov/articles
- group: agent
  href: https://artifacts.apis.io/recreation-gov/agentic-access/recreation-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recreation-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/recreation-gov/security/recreation-gov-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recreation-gov-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/recreation-gov/security/recreation-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recreation-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/recreation-gov/authentication/recreation-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recreation-gov-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.recreation.gov
- group: docs
  title: ''
  type: Documentation
  url: https://ridb.recreation.gov/docs
- group: agent
  title: ''
  type: LlmsText
  url: https://www.recreation.gov/llms.txt
created: '2025-03-01'
description: The Recreation Information Database (RIDB) provides data resources to citizens, offering a single point of access to information about recreational opportunities nationwide. The RIDB represents an authoritative source of information and services for millions of visitors to federal lands, historic sites, museums, and other attractions/resources.
finops:
- has_sources: false
  method: generated
  name: Recreation.gov Finops
  primary_unit: request
  service_category: API
  slug: recreation-gov-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/recreation-gov.png
layout: provider
modified: '2026-10-06'
name: Recreation.gov
nav: Providers
network: true
overview: 'Recreation.gov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Activities API, Campsites API, Events API, and 7 more. Tagged areas include Recreation, Federal, Camping, Outdoors, and Public Lands.


  The Recreation.gov catalog on APIs.io includes 1 Spectral governance ruleset.


  Recreation.gov''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Recreation.gov Plans Pricing
  plan_count: 3
  slug: recreation-gov-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Recreation.gov Rate Limits
  slug: recreation-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Recreation.gov API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: recreation-gov-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 13.3
      score: 20.0
      weight: 0.15
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/recreation-gov/recreation-gov-2026-06-20T192708.png
security:
- kind: authentication
  name: Recreation.gov Authentication
  slug: recreation-gov-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Recreation.gov Domain Security
  slug: recreation-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Recreation.gov Vulnerability Disclosure
  slug: recreation-gov-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: recreation-gov
tags:
- Recreation
- Federal
- Camping
- Outdoors
- Public Lands
website: https://www.recreation.gov
---

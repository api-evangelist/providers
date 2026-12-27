---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Halo Agentic Access
  operation_count: 72
  slug: halo-agentic-access
  summary_line: 72 operations
api_count: 4
apis:
- baseURL: https://s3publicapis.azure-api.net/stats
  baseurl_source: declared
  description: The H5pc API from Halo — 3 operation(s) for h5pc.
  name: Halo H5pc API
  slug: halo-h5pc-api
- baseURL: https://s3publicapis.azure-api.net/metadata
  baseurl_source: declared
  description: The H5 API from Halo — 44 operation(s) for h5.
  name: Halo H5 API
  slug: halo-h5-api
- baseURL: https://s3publicapis.azure-api.net/metadata
  baseurl_source: declared
  description: The Hw2 API from Halo — 25 operation(s) for hw2.
  name: Halo Hw2 API
  slug: halo-hw2-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/halo/capabilities/halo-capability-edges.yml
  title: Halo Business Capability Map
  type: CapabilityMap
  url: capabilities/halo-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/halo/vocabulary/halo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/halo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/halo/agentic-access/halo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/halo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/halo/rate-limits/halo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/halo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/halo/rules/halo-rules.yml
  title: ''
  type: Spectral
  url: rules/halo-rules.yml
- group: design
  href: https://artifacts.apis.io/halo/conventions/halo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/halo-conventions.yml
- group: design
  href: https://artifacts.apis.io/halo/errors/halo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/halo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/halo/conformance/halo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halo-conformance.yml
- group: other
  href: https://artifacts.apis.io/halo/hosts/halo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/halo-hosts.yml
- group: other
  href: https://artifacts.apis.io/halo/vendors/halo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/halo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/halo/authentication/halo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/halo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/halo/security/halo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.haloapi.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.haloapi.com/terms-of-use
- group: docs
  title: ''
  type: APIReference
  url: https://developer.haloapi.com/apis
- group: commercial
  href: https://artifacts.apis.io/halo/terms/halo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halo/eligibility/halo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/halo/data-license/halo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/halo-data-license.yml
created: '2026-05-28'
description: 'The Halo Public API (Beta) is Microsoft''s game data API for Halo 5: Guardians and Halo Wars 2, published through an Azure API Management developer portal at developer.haloapi.com. It exposes four read-only REST APIs - Metadata, Profile, Stats and UGC (user-generated content) - authenticated with an Ocp-Apim-Subscription-Key obtained by subscribing to the Developer Access product, which is limited to 10 requests per 10 seconds. Use is governed by the Halo Game Data Terms of Use.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/halo.png
layout: provider
modified: '2026-11-05'
name: Halo
nav: Providers
network: true
overview: 'Halo publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: H5pc API, H5 API, and Hw2 API. Tagged areas include Game Data, Gaming, Halo, Microsoft, and Player Statistics.


  The Halo catalog on APIs.io includes 1 Spectral governance ruleset.


  Halo''s developer surface includes authentication, API reference, and 17 more developer resources.'
plans:
- name: Halo Plans Pricing
  plan_count: 0
  slug: halo-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Halo Rate Limits
  slug: halo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Halo API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: halo-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 33.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.81
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 49.7
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/halo/halo-2026-06-20T182500.png
security:
- kind: authentication
  name: Halo Authentication
  slug: halo-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Halo Domain Security
  slug: halo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: halo
tags:
- Game Data
- Gaming
- Halo
- Microsoft
- Player Statistics
- Public APIs
- Video Games
- Xbox
website: https://developer.haloapi.com/
---

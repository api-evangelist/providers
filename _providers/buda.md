---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.buda.com/api/v2
  baseurl_source: declared
  description: 'Buda API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Buda API
  slug: buda-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/buda/capabilities/buda-capability-edges.yml
  title: Buda Business Capability Map
  type: CapabilityMap
  url: capabilities/buda-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/buda/rules/buda-rules.yml
  title: ''
  type: Spectral
  url: rules/buda-rules.yml
- group: design
  href: https://artifacts.apis.io/buda/json-ld/buda-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/buda-context.jsonld
- group: design
  href: https://artifacts.apis.io/buda/vocabulary/buda-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/buda-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/buda/data-model/buda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buda-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://buda.com/security-policy.txt
- group: design
  href: https://artifacts.apis.io/buda/conformance/buda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buda-conformance.yml
- group: agent
  href: https://artifacts.apis.io/buda/llms/buda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buda-llms.txt
- group: auth
  href: https://artifacts.apis.io/buda/well-known/buda-soporte-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buda-soporte-security.txt
- group: auth
  href: https://artifacts.apis.io/buda/well-known/buda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buda-security.txt
- group: auth
  href: https://artifacts.apis.io/buda/well-known/buda-buda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buda-buda-security.txt
- group: agent
  href: https://artifacts.apis.io/buda/well-known/buda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buda-well-known.yml
- group: other
  href: https://artifacts.apis.io/buda/hosts/buda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buda-hosts.yml
- group: other
  href: https://artifacts.apis.io/buda/vendors/buda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buda-vendors.yml
- group: build
  href: https://artifacts.apis.io/buda/packages/buda-packages.yml
  title: ''
  type: SDKs
  url: packages/buda-packages.yml
- group: build
  href: https://artifacts.apis.io/buda/packages/buda-packages.yml
  title: ''
  type: Packages
  url: packages/buda-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.buda.com/
- group: auth
  href: https://artifacts.apis.io/buda/security/buda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/buda/security/buda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buda.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.buda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.buda.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.buda.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.buda.com/
- group: operate
  title: ''
  type: Support
  url: https://soporte.buda.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.buda.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buda.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buda.com/politica-de-privacidad
coverage:
  checked: '2026-11-16'
  detail: API reference page https://www.buda.com/api returns HTTP 403, indicating authentication is required to access the API.
  evidence:
  - status: 403
    url: https://www.buda.com/api
  reason: auth-required
  state: gated
created: '2026-11-16'
description: Buda is a Chile‑based cryptocurrency exchange offering buying, selling and trading of Bitcoin, stablecoins and other digital assets. It serves individuals and businesses across Chile, Peru, Colombia and globally, providing wallet services, OTC trades, BudaPRO for enterprises, and API access for developers. The platform emphasizes security, regulatory compliance, and local currency support, aiming to make crypto accessible to a broad audience.
image: https://www.buda.com/chile/open-graph.png
json_schemas:
- name: GetMarketsResponse
  property_count: 13
  slug: buda-get-markets-response
- name: GetOrdersByClientIdResponse
  property_count: 16
  slug: buda-get-orders-by-client-id-response
- name: GetRemittanceRecipientsResponse
  property_count: 10
  slug: buda-get-remittance-recipients-response
- name: GetRemittancesResponse
  property_count: 12
  slug: buda-get-remittances-response
- name: PostReservedPriceOrdersResponse
  property_count: 15
  slug: buda-post-reserved-price-orders-response
- name: PutOrdersResponse
  property_count: 16
  slug: buda-put-orders-response
jsonld:
- class_count: 26
  name: Buda Context
  property_count: 98
  slug: buda-context
layout: provider
modified: '2026-11-16'
name: Buda
nav: Providers
network: true
overview: 'Buda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Stablecoins.


  The Buda catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Buda''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 23 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Buda API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 2
  slug: buda-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 33.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Buda Domain Security
  slug: buda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Buda Vulnerability Disclosure
  slug: buda-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: buda
tags:
- Stablecoins
website: https://buda.com/
---

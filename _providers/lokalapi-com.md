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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'lokalapi API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: lokalapi API
  slug: lokalapi-com-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/lokalapi-com/capabilities/lokalapi-com-capability-edges.yml
  title: lokalapi Business Capability Map
  type: CapabilityMap
  url: capabilities/lokalapi-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/lokalapi-com/rules/lokalapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lokalapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lokalapi-com/vocabulary/lokalapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lokalapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lokalapi-com/conformance/lokalapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lokalapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lokalapi-com/llms/lokalapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lokalapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lokalapi-com/hosts/lokalapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lokalapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lokalapi-com/vendors/lokalapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lokalapi-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lokalapi-com/security/lokalapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lokalapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lokalapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.lokalapi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.lokalapi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://lokalapi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lokalapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lokalapi.com/datenschutz
coverage:
  checked: '2026-11-17'
  detail: The provider offers an API but provides no public documentation or machine‑readable contract.
  evidence:
  - status: 404
    url: https://api.lokalapi.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: Lokalapi provides Indonesian reference data for AI agents via a pay‑per‑request JSON API. It offers official region codes, administrative divisions, and the 2025 KBLI business classification. Users can query provinces, regencies, districts, villages, and convert KBLI codes without needing an account or subscription, paying per successful request in USDC on Base. The service supports both Indonesian and English queries and includes comprehensive coverage of Indonesia’s administrative hierarchy and business classification data.
layout: provider
modified: '2026-11-17'
name: lokalapi
nav: Providers
network: true
overview: 'lokalapi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Indonesia, and Reference.


  The lokalapi catalog on APIs.io includes 1 Spectral governance ruleset.


  lokalapi''s developer surface includes documentation, API reference, pricing, and 11 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: lokalapi API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: lokalapi-com-rules
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.85
  coverage:
    artifact_dirs: 15
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lokalapi-com/lokalapi-com-2026-12-08T225222.png
security:
- kind: domain-security
  name: lokalapi Domain Security
  slug: lokalapi-com-domain-security
  summary_line: TLSv1.3
slug: lokalapi-com
tags:
- Company
- Data
- Indonesia
- Reference
website: https://lokalapi.com/
---

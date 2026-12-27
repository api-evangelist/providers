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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Spotwatts Agentic Access
  operation_count: 10
  slug: spotwatts-com-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- baseURL: https://spotwatts.com/api/v1
  baseurl_source: declared
  description: The Now.json API from Spotwatts — 2 operation(s) for now.json.
  name: Spotwatts Now.json API
  slug: spotwatts-com-now-json-api
- baseURL: https://spotwatts.com/api/v1
  baseurl_source: declared
  description: The Prices API from Spotwatts — 1 operation(s) for prices.
  name: Spotwatts Prices API
  slug: spotwatts-com-prices-api
- baseURL: https://spotwatts.com/api/v1
  baseurl_source: declared
  description: The Spotwatts Electricity Price API API from Spotwatts — 1 operation(s) for spotwatts electricity price api.
  name: Spotwatts Spotwatts Electricity Price API
  slug: spotwatts-com-spotwatts-electricity-price-api-api
- baseURL: https://spotwatts.com/api/v1
  baseurl_source: declared
  description: The Zones.json API from Spotwatts — 1 operation(s) for zones.json.
  name: Spotwatts Zones.json API
  slug: spotwatts-com-zones-json-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/spotwatts-com/agentic-access/spotwatts-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spotwatts-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spotwatts-com/rules/spotwatts-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spotwatts-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spotwatts-com/json-ld/spotwatts-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spotwatts-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/spotwatts-com/vocabulary/spotwatts-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spotwatts-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spotwatts-com/data-model/spotwatts-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spotwatts-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/spotwatts-com/errors/spotwatts-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spotwatts-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spotwatts-com/conformance/spotwatts-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spotwatts-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/spotwatts-com/hosts/spotwatts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spotwatts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spotwatts-com/vendors/spotwatts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spotwatts-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spotwatts-com/security/spotwatts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotwatts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spotwatts.com
- group: docs
  title: ''
  type: Documentation
  url: https://spotwatts.com/en/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spotwatts.com/en/api
- group: start
  title: ''
  type: GettingStarted
  url: https://spotwatts.com/en/api
- group: operate
  title: ''
  type: Support
  url: https://spotwatts.com/en/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spotwatts.com/en/privacy
created: '2026-11-22'
description: Spotwatts provides a free, public API delivering day‑ahead electricity spot prices for the Nordics and Baltic countries (Norway, Denmark, Sweden, Finland, Estonia, Lithuania, Latvia). The service aggregates data from the European day‑ahead auction and presents it as JSON without requiring an API key, sign‑up, or authentication. It also offers widgets for easy embedding and clear attribution guidelines, aiming to support developers, analysts, and anyone needing transparent energy price data.
image: https://spotwatts.com/img/og/home.png?v=2
json_schemas:
- name: Day
  property_count: 18
  slug: spotwatts-com-day
- name: Now
  property_count: 12
  slug: spotwatts-com-now
jsonld:
- class_count: 3
  name: Spotwatts Com Context
  property_count: 26
  slug: spotwatts-com-context
layout: provider
modified: '2026-11-22'
name: Spotwatts
nav: Providers
network: true
overview: 'Spotwatts publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Now.json API, Prices API, Spotwatts Electricity Price API, and 1 more. Tagged areas include Electricity Prices, Nord Pool, and Spot Market.


  The Spotwatts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spotwatts'' developer surface includes documentation, getting-started guide, support, and 13 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Spotwatts API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: spotwatts-com-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 13.2
      score: 8.9
      weight: 0.15
    base: 35.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.12
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 35.6
    contract_quality: 61.3
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Spotwatts Domain Security
  slug: spotwatts-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spotwatts-com
tags:
- Electricity Prices
- Nord Pool
- Spot Market
website: https://spotwatts.com
---

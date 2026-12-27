---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tirbar – Brawl Stars Predictions API Agentic Access
  operation_count: 1
  slug: tirbar-brawl-stars-predictions-api-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Provides win‑probability forecasts for Brawl Stars matches. Includes pre‑match probabilities, historical benchmarks and commercial forecasts.
  name: Tirbar Commercial Forecasts API
  slug: tirbar-commercial-forecasts-api
- baseURL: https://tirbar.pl
  baseurl_source: declared
  description: The Client API from Tirbar – Brawl Stars Predictions API, for client.
  name: Tirbar – Brawl Stars Predictions API Client API
  slug: tirbar-brawl-stars-predictions-api-client-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/agentic-access/tirbar-brawl-stars-predictions-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tirbar-brawl-stars-predictions-api-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/rules/tirbar-brawl-stars-predictions-api-rules.yml
  title: ''
  type: Spectral
  url: rules/tirbar-brawl-stars-predictions-api-rules.yml
- group: design
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/json-ld/tirbar-brawl-stars-predictions-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tirbar-brawl-stars-predictions-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/vocabulary/tirbar-brawl-stars-predictions-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tirbar-brawl-stars-predictions-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/data-model/tirbar-brawl-stars-predictions-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tirbar-brawl-stars-predictions-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/errors/tirbar-brawl-stars-predictions-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tirbar-brawl-stars-predictions-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/conformance/tirbar-brawl-stars-predictions-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tirbar-brawl-stars-predictions-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/llms/tirbar-brawl-stars-predictions-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tirbar-brawl-stars-predictions-api-llms.txt
- group: other
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/hosts/tirbar-brawl-stars-predictions-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tirbar-brawl-stars-predictions-api-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://tirbar.pl/client/login
- group: auth
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/authentication/tirbar-brawl-stars-predictions-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tirbar-brawl-stars-predictions-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tirbar-brawl-stars-predictions-api/security/tirbar-brawl-stars-predictions-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tirbar-brawl-stars-predictions-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tirbar.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://tirbar.pl/api-overview/
- group: docs
  title: ''
  type: APIReference
  url: https://tirbar.pl/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://tirbar.pl/#pilot-en
- group: operate
  title: ''
  type: Support
  url: https://tirbar.pl/#pilot-en
created: '2026-12-14'
description: Tirbar provides an independent Brawl Stars win‑probability forecasting API designed for sportsbooks, esports publishers, data providers and trading teams. The service delivers pre‑match win probabilities, historical benchmarks and commercial forecasts in a structured JSON format, accompanied by an OpenAPI specification and integration guidance. It aims to enable businesses to incorporate reliable esports predictions into betting, analytics and gaming platforms.
jsonld:
- class_count: 1
  name: Tirbar Brawl Stars Predictions Api Context
  property_count: 12
  slug: tirbar-brawl-stars-predictions-api-context
layout: provider
modified: '2026-12-14'
name: Tirbar – Brawl Stars Predictions API
nav: Providers
network: true
overview: 'Tirbar – Brawl Stars Predictions API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Client API, and 1 more. Tagged areas include Company, Brawl Stars, Esports, and Forecasting.


  The Tirbar – Brawl Stars Predictions API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tirbar – Brawl Stars Predictions API''s developer surface includes authentication, documentation, API reference, pricing, support, and 12 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Tirbar – Brawl Stars Predictions API API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: tirbar-brawl-stars-predictions-api-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.6
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Tirbar – Brawl Stars Predictions API Authentication
  slug: tirbar-brawl-stars-predictions-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tirbar – Brawl Stars Predictions API Domain Security
  slug: tirbar-brawl-stars-predictions-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tirbar-brawl-stars-predictions-api
tags:
- Company
- Brawl Stars
- Esports
- Forecasting
website: https://tirbar.pl/
---

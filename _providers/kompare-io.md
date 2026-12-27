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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Kompare travel search Agentic Access
  operation_count: 7
  slug: kompare-io-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.kompare.io
  baseurl_source: declared
  description: The Destinations API from Kompare travel search, for destinations.
  name: Kompare travel search Destinations API
  slug: kompare-io-destinations-api
- baseURL: https://api.kompare.io
  baseurl_source: declared
  description: The Markets API from Kompare travel search, for markets.
  name: Kompare travel search Markets API
  slug: kompare-io-markets-api
- baseURL: https://api.kompare.io
  baseurl_source: declared
  description: The Search API from Kompare travel search, for search.
  name: Kompare travel search Search API
  slug: kompare-io-search-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/kompare-io/agentic-access/kompare-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kompare-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kompare-io/rules/kompare-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kompare-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kompare-io/vocabulary/kompare-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kompare-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kompare-io/errors/kompare-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kompare-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kompare-io/conformance/kompare-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kompare-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kompare-io/llms/kompare-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kompare-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kompare-io/well-known/kompare-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kompare-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kompare-io/hosts/kompare-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kompare-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kompare-io/vendors/kompare-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kompare-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.kompare.io</code
- group: auth
  href: https://artifacts.apis.io/kompare-io/authentication/kompare-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kompare-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kompare-io/security/kompare-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kompare-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kompare.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.kompare.io/v1/docs
- group: docs
  href: https://artifacts.apis.io/kompare-io/openapi/kompare-io-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/kompare-io-openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://api.kompare.io/v1/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kompare.io/developers/terms
created: '2026-12-25'
description: Kompare is a travel search platform that aggregates package holidays from a wide range of Danish and international travel agencies. It offers a public Search API for publishers and developers, allowing them to retrieve holiday listings, markets, and booking links that are credited to the publisher. The service supports multiple markets and languages, provides test and live API keys, and includes detailed documentation for integration. The platform aims to simplify travel package discovery and enable partners to monetize bookings through commission.
image: https://kompare.io/og/v2/site.jpg
layout: provider
modified: '2026-12-25'
name: Kompare travel search
nav: Providers
network: true
overview: 'Kompare travel search publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Destinations API, Markets API, and Search API. Tagged areas include Travel, Travel API, and Travel Search.


  The Kompare travel search catalog on APIs.io includes 1 Spectral governance ruleset.


  Kompare travel search''s developer surface includes authentication, documentation, API reference, and 14 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Kompare travel search API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: kompare-io-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 52.2
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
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
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kompare travel search Authentication
  slug: kompare-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kompare travel search Domain Security
  slug: kompare-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kompare-io
tags:
- Travel
- Travel API
- Travel Search
website: https://kompare.io/
---

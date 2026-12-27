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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://godric.io
  baseurl_source: declared
  description: Godric API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Godric API
  slug: godric-io-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/godric-io/capabilities/godric-io-capability-edges.yml
  title: Godric Business Capability Map
  type: CapabilityMap
  url: capabilities/godric-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/godric-io/rules/godric-io-rules.yml
  title: ''
  type: Spectral
  url: rules/godric-io-rules.yml
- group: design
  href: https://artifacts.apis.io/godric-io/vocabulary/godric-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/godric-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/godric-io/conformance/godric-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/godric-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/godric-io/llms/godric-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/godric-io-llms.txt
- group: other
  href: https://artifacts.apis.io/godric-io/hosts/godric-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/godric-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/godric-io/vendors/godric-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/godric-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/godric-io/security/godric-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godric-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://godric.io/
- group: docs
  title: ''
  type: Documentation
  url: https://godric.io/data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://godric.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://godric.io/privacy
coverage:
  checked: '2026-11-29'
  detail: The provider's documentation page https://godric.io/data returns HTML but offers no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://godric.io/data
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Godric provides comprehensive Bitcoin market data, including price history, charts, technical indicators, and calculators. Their platform aggregates data from multiple exchanges, offering transparent sources and methods for each metric. Users can explore real-time and historical market trends, access detailed analytics, and integrate the data via APIs for financial applications, research, and trading tools. The service emphasizes accuracy, reliability, and open access to cryptocurrency market insights.
image: https://godric.io/og.png?v=31efbf2aa768
layout: provider
modified: '2026-11-29'
name: Godric
nav: Providers
network: true
overview: 'Godric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Market Data, Cryptocurrency, and Analytics.


  The Godric catalog on APIs.io includes 1 Spectral governance ruleset.


  Godric''s developer surface includes documentation and 11 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Godric API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: godric-io-rules
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 20.6
      score: 15.6
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.52
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/godric-io/godric-io-2026-12-08T212710.png
security:
- kind: domain-security
  name: Godric Domain Security
  slug: godric-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: godric-io
tags:
- Company
- Bitcoin
- Market Data
- Cryptocurrency
- Analytics
website: https://godric.io/
---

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
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.marketingburos.nl/privacy
- group: agent
  href: https://artifacts.apis.io/marketingburos-nl/llms/marketingburos-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketingburos-nl-llms.txt
- group: auth
  href: https://artifacts.apis.io/marketingburos-nl/well-known/marketingburos-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marketingburos-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/marketingburos-nl/well-known/marketingburos-nl-marketingburos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marketingburos-nl-marketingburos-security.txt
- group: agent
  href: https://artifacts.apis.io/marketingburos-nl/well-known/marketingburos-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketingburos-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketingburos-nl/hosts/marketingburos-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketingburos-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketingburos-nl/vendors/marketingburos-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketingburos-nl-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marketingburos.nl/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marketingburos.nl/bureau/plans-pixels-661400
- group: start
  title: ''
  type: Login
  url: https://www.marketingburos.nl/login
- group: auth
  href: https://artifacts.apis.io/marketingburos-nl/security/marketingburos-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marketingburos-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketingburos-nl/security/marketingburos-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketingburos-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketingburos.nl/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.marketingburos.nl/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Marketingburos is a Dutch platform that helps users shortlist marketing agencies based on evidence rather than pitch. By answering eight targeted questions, visitors receive a curated list of up to three agencies that match their goals, budget, and specialization. The service aggregates public case studies and source information, ensuring transparent comparisons without charging agencies for placement. It emphasizes data-driven selection, privacy, and free access for users.
image: https://www.marketingburos.nl/opengraph-image?3d5ed2eeb3546996
layout: provider
modified: '2026-11-17'
name: Marketingburos
nav: Providers
network: true
overview: 'Marketingburos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Platform, Dutch, and Agency-Selection.


  Marketingburos'' developer surface includes pricing and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 12.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marketingburos-nl/marketingburos-nl-2026-12-08T230158.png
security:
- kind: domain-security
  name: Marketingburos Domain Security
  slug: marketingburos-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Marketingburos Vulnerability Disclosure
  slug: marketingburos-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: marketingburos-nl
tags:
- Marketing
- Platform
- Dutch
- Agency-Selection
website: https://marketingburos.nl/
---

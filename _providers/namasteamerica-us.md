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
    agentic_access: derived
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
  score: 1.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Namaste America Agentic Access
  operation_count: 1
  slug: namasteamerica-us-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read-only JSON search over a directory of Indian-American businesses, temples, and events across the USA.
  name: Search API
  slug: search-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/namasteamerica-us/agentic-access/namasteamerica-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namasteamerica-us-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/namasteamerica-us/rules/namasteamerica-us-rules.yml
  title: ''
  type: Spectral
  url: rules/namasteamerica-us-rules.yml
- group: design
  href: https://artifacts.apis.io/namasteamerica-us/conformance/namasteamerica-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namasteamerica-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namasteamerica-us/llms/namasteamerica-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namasteamerica-us-llms.txt
- group: agent
  href: https://artifacts.apis.io/namasteamerica-us/well-known/namasteamerica-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namasteamerica-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/namasteamerica-us/hosts/namasteamerica-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namasteamerica-us-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://namasteamerica.us/news
- group: auth
  href: https://artifacts.apis.io/namasteamerica-us/security/namasteamerica-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namasteamerica-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namasteamerica.us/
- group: company
  title: ''
  type: About
  url: https://namasteamerica.us/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namasteamerica.us/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namasteamerica.us/terms
- group: operate
  title: ''
  type: Contact
  url: https://namasteamerica.us/contact
created: '2026-11-19'
description: Namaste America is an online directory and guide to Indian American businesses, cultural sites, and services across the United States. It helps users find Indian restaurants, sweets, temples, doctors, events, classes, salons, and jewelry, and even offers an AI assistant named Dost for text or voice queries. The platform aims to connect the Indian diaspora with community resources and support cultural exchange.
image: https://namasteamerica.us/og.png
layout: provider
modified: '2026-11-19'
name: Namaste America
nav: Providers
network: true
overview: 'Namaste America is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, Indian-American, Culture, Business, and Community.


  The Namaste America catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Namaste America API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: namasteamerica-us-rules
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 13.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    agentic_access: derived
    conformance: derived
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
security:
- kind: domain-security
  name: Namaste America Domain Security
  slug: namasteamerica-us-domain-security
  summary_line: TLSv1.3 · HSTS
slug: namasteamerica-us
tags:
- Directory
- Indian-American
- Culture
- Business
- Community
website: https://namasteamerica.us/
---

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
    agent_skills: documented
    agentic_access: derived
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
  score: 4.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Subletka Agentic Access
  operation_count: 1
  slug: subletka-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read‑only search over every active Subletka listing.
  name: Subletka API
  slug: subletka-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/subletka-com/agentic-access/subletka-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subletka-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/subletka-com/rules/subletka-com-rules.yml
  title: ''
  type: Spectral
  url: rules/subletka-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/subletka-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/subletka-com/security/subletka-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/subletka-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/subletka-com/conformance/subletka-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subletka-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/subletka-com/llms/subletka-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subletka-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/subletka-com/well-known/subletka-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/subletka-com-security.txt
- group: agent
  href: https://artifacts.apis.io/subletka-com/well-known/subletka-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/subletka-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/subletka-com/hosts/subletka-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/subletka-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subletka.com/pl/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://subletka.com/pl/privacy
- group: auth
  href: https://artifacts.apis.io/subletka-com/security/subletka-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/subletka-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/subletka-com/security/subletka-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subletka-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subletka.com/
created: '2026-11-25'
description: Subletka is an online platform that connects users looking for short‑term subleases of rooms and apartments in Warsaw and Krakow. It offers searchable listings, direct contact with landlords, and tools to manage bookings, catering to both locals and travelers seeking flexible housing solutions.
image: https://subletka.com/og.png
layout: provider
modified: '2026-11-25'
name: Subletka
nav: Providers
network: true
overview: 'Subletka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Housing, Sublet, Real Estate, Poland, and Marketplace.


  The Subletka catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Subletka API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: subletka-com-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 16.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.85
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
    developer_ergonomics: 6.3
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 17.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Subletka Domain Security
  slug: subletka-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Subletka Vulnerability Disclosure
  slug: subletka-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: subletka-com
tags:
- Housing
- Sublet
- Real Estate
- Poland
- Marketplace
website: https://subletka.com/
---

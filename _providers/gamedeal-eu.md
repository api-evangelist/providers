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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GameDeal Agentic Access
  operation_count: 1
  slug: gamedeal-eu-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Unauthenticated read‑only JSON API for public games, visible offers, tracked shops, and health.
  name: GameDeal Public API
  slug: gamedeal-public-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/gamedeal-eu/agentic-access/gamedeal-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gamedeal-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gamedeal-eu/rules/gamedeal-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/gamedeal-eu-rules.yml
- group: agent
  href: https://artifacts.apis.io/gamedeal-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/gamedeal-eu/security/gamedeal-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gamedeal-eu-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gamedeal-eu/conformance/gamedeal-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gamedeal-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gamedeal-eu/llms/gamedeal-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gamedeal-eu-llms.txt
- group: auth
  href: https://artifacts.apis.io/gamedeal-eu/well-known/gamedeal-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gamedeal-eu-security.txt
- group: agent
  href: https://artifacts.apis.io/gamedeal-eu/well-known/gamedeal-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gamedeal-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/gamedeal-eu/hosts/gamedeal-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gamedeal-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/gamedeal-eu/vendors/gamedeal-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gamedeal-eu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gamedeal.eu/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gamedeal.eu/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://gamedeal.eu/news
- group: docs
  title: ''
  type: Documentation
  url: https://gamedeal.eu/guides
- group: docs
  title: ''
  type: APIReference
  url: https://gamedeal.eu/api.md
- group: auth
  href: https://artifacts.apis.io/gamedeal-eu/security/gamedeal-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gamedeal-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gamedeal-eu/security/gamedeal-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamedeal-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gamedeal.eu/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gamedeal.eu/.well-known/agent-skills/index.json
created: '2026-11-09'
description: GameDeal is a European platform that aggregates current PC game deals from multiple online shops. It lets users compare prices, view activation platforms, and see historical lowest prices, helping gamers find the best purchase option before buying. The service also provides news and shop information across the EU market.
image: https://gamedeal.eu/brand/gamedeal-mark.svg
layout: provider
modified: '2026-11-09'
name: GameDeal
nav: Providers
network: true
overview: 'GameDeal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Deals, Price Comparison, and European.


  The GameDeal catalog on APIs.io includes 1 Spectral governance ruleset.


  GameDeal''s developer surface includes documentation, API reference, and 17 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: GameDeal API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: gamedeal-eu-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.62
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 22.6
    discoverability: 85.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gamedeal-eu/gamedeal-eu-2026-12-08T211328.png
security:
- kind: domain-security
  name: GameDeal Domain Security
  slug: gamedeal-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GameDeal Vulnerability Disclosure
  slug: gamedeal-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gamedeal-eu
tags:
- Company
- Gaming
- Deals
- Price Comparison
- European
website: https://gamedeal.eu/
---

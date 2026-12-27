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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Quick Lotto Agentic Access
  operation_count: 5
  slug: quicklotto-io-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Lottery results API providing draw numbers and related data.
  name: Quick Lotto API
  slug: quick-lotto-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/quicklotto-io/agentic-access/quicklotto-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quicklotto-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quicklotto-io/rules/quicklotto-io-rules.yml
  title: ''
  type: Spectral
  url: rules/quicklotto-io-rules.yml
- group: design
  href: https://artifacts.apis.io/quicklotto-io/errors/quicklotto-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quicklotto-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quicklotto-io/conformance/quicklotto-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quicklotto-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quicklotto-io/llms/quicklotto-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quicklotto-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/quicklotto-io/well-known/quicklotto-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quicklotto-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/quicklotto-io/hosts/quicklotto-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quicklotto-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/quicklotto-io/vendors/quicklotto-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quicklotto-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://quicklotto.io/trust
- group: start
  title: ''
  type: Login
  url: https://quicklotto.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://quicklotto.io/lottery/guides
- group: docs
  title: ''
  type: APIReference
  url: https://quicklotto.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/quicklotto-io/security/quicklotto-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quicklotto-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quicklotto.io/
- group: company
  title: ''
  type: About
  url: https://quicklotto.io/about
- group: operate
  title: ''
  type: Contact
  url: https://quicklotto.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quicklotto.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quicklotto.io/privacy
created: '2026-11-22'
description: Quick Lotto is a lottery betting platform that offers fixed‑odds bets on official lottery draws worldwide, including EuroMillions, Powerball, and many regional games. Users can place bets, view live results, and withdraw winnings instantly. The service emphasizes fast payouts, provably fair RNG, and responsible gambling features.
image: https://quicklotto.io/opengraph-image.png?opengraph-image.294hxin40k33b.png?dpl=c3577794e12a8f12fb4496dc966641437eb78da7
layout: provider
modified: '2026-11-22'
name: Quick Lotto
nav: Providers
network: true
overview: 'Quick Lotto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lottery, Betting, Gaming, Finance, and India.


  The Quick Lotto catalog on APIs.io includes 1 Spectral governance ruleset.


  Quick Lotto''s developer surface includes documentation, API reference, and 16 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Quick Lotto API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: quicklotto-io-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 20.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quick Lotto Domain Security
  slug: quicklotto-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quicklotto-io
tags:
- Lottery
- Betting
- Gaming
- Finance
- India
website: https://quicklotto.io/
---

---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PokerData Agentic Access
  operation_count: 31
  slug: pokerdata-io-agentic-access
  summary_line: 31 operations · 2 acting
api_count: 1
apis:
- baseURL: https://pokerdata.io
  baseurl_source: declared
  description: The Grading API from PokerData — 1 operation(s) for grading.
  name: PokerData Grading API
  slug: pokerdata-io-grading-api
- baseURL: https://pokerdata.io
  baseurl_source: declared
  description: The NLHE API from PokerData — 9 operation(s) for nlhe.
  name: PokerData NLHE API
  slug: pokerdata-io-nlhe-api
- baseURL: https://pokerdata.io
  baseurl_source: declared
  description: The NLHE MTT 8-max API from PokerData — 5 operation(s) for nlhe mtt 8-max.
  name: PokerData NLHE MTT 8-max API
  slug: pokerdata-io-nlhe-mtt-8-max-api
- baseURL: https://pokerdata.io
  baseurl_source: declared
  description: The PLO 6-max API from PokerData — 5 operation(s) for plo 6-max.
  name: PokerData PLO 6-max API
  slug: pokerdata-io-plo-6-max-api
- baseURL: https://pokerdata.io
  baseurl_source: declared
  description: The PLO 9-max API from PokerData — 5 operation(s) for plo 9-max.
  name: PokerData PLO 9-max API
  slug: pokerdata-io-plo-9-max-api
- baseURL: https://pokerdata.io
  baseurl_source: declared
  description: The Postflop API from PokerData — 2 operation(s) for postflop.
  name: PokerData Postflop API
  slug: pokerdata-io-postflop-api
- baseURL: https://pokerdata.io
  baseurl_source: declared
  description: The Replays API from PokerData — 2 operation(s) for replays.
  name: PokerData Replays API
  slug: pokerdata-io-replays-api
- baseURL: https://pokerdata.io
  baseurl_source: declared
  description: The Requests API from PokerData — 1 operation(s) for requests.
  name: PokerData Requests API
  slug: pokerdata-io-requests-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/pokerdata-io/agentic-access/pokerdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pokerdata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pokerdata-io/rate-limits/pokerdata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pokerdata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pokerdata-io/plans/pokerdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pokerdata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pokerdata-io/rules/pokerdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pokerdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pokerdata-io/vocabulary/pokerdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pokerdata-io-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/pokerdata-io/authentication/pokerdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pokerdata-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pokerdata-io/errors/pokerdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pokerdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pokerdata-io/conformance/pokerdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pokerdata-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pokerdata-io/llms/pokerdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pokerdata-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pokerdata-io/well-known/pokerdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pokerdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pokerdata-io/hosts/pokerdata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pokerdata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pokerdata-io/vendors/pokerdata-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pokerdata-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pokerdata.io/terms
- group: operate
  title: ''
  type: Support
  url: https://pokerdata.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://pokerdata.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pokerdata.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pokerdata.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pokerdata.io/
- group: auth
  href: https://artifacts.apis.io/pokerdata-io/security/pokerdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pokerdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pokerdata.io/
created: '2026-11-21'
description: PokerData provides a downloadable library of GTO poker solver simulations for NLHE and PLO. It offers preflop ranges, postflop strategy, and EV data via a JSON ranges API and an MCP server. Users can access free 6-max NL preflop ranges and purchase full simulation bundles.
image: https://pokerdata.io/opengraph-image?ea3b97733ef6e286
layout: provider
modified: '2026-11-21'
name: PokerData
nav: Providers
network: true
overview: 'PokerData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Grading API, NLHE API, NLHE MTT 8-max API, and 5 more. Tagged areas include Poker, GTO, solver, NLHE, and PLO.


  The PokerData catalog on APIs.io includes 1 Spectral governance ruleset.


  PokerData''s developer surface includes authentication, support, pricing, documentation, and 16 more developer resources.'
plans:
- name: PokerData Plans Pricing
  plan_count: 4
  slug: pokerdata-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 6
  name: PokerData Rate Limits
  slug: pokerdata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: PokerData API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: pokerdata-io-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 54.8
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PokerData Authentication
  slug: pokerdata-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PokerData Domain Security
  slug: pokerdata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pokerdata-io
tags:
- Poker
- GTO
- solver
- NLHE
- PLO
website: https://pokerdata.io/
---

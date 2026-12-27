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
  name: The Odds Gap Agentic Access
  operation_count: 1
  slug: theoddsgap-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Ask a sports betting price question in plain English and get an answer from The Odds Gap's own scans of US sportsbooks and prediction-market exchanges.
  name: The Odds Gap Assistant API
  slug: the-odds-gap-assistant-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/theoddsgap-com/agentic-access/theoddsgap-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/theoddsgap-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/theoddsgap-com/rules/theoddsgap-com-rules.yml
  title: ''
  type: Spectral
  url: rules/theoddsgap-com-rules.yml
- group: design
  href: https://artifacts.apis.io/theoddsgap-com/errors/theoddsgap-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theoddsgap-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theoddsgap-com/conformance/theoddsgap-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theoddsgap-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theoddsgap-com/llms/theoddsgap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theoddsgap-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theoddsgap-com/well-known/theoddsgap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theoddsgap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theoddsgap-com/hosts/theoddsgap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theoddsgap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theoddsgap-com/vendors/theoddsgap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theoddsgap-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://theoddsgap.com/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://theoddsgap.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://theoddsgap.com/discord-bot/setup
- group: docs
  title: ''
  type: APIReference
  url: https://theoddsgap.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/theoddsgap-com/security/theoddsgap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theoddsgap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theoddsgap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://theoddsgap.com/api-docs
- group: company
  title: ''
  type: Blog
  url: https://theoddsgap.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theoddsgap.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theoddsgap.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://theoddsgap.com/offers
created: '2026-11-26'
description: The Odds Gap provides a free line‑shopping tool for U.S. sports bettors, comparing odds across every major sportsbook and prediction markets. It scans data feeds continuously, showing the best price for each bet and offering tools like slip tracking, hedging, and odds widgets. Operated by a single founder, the service is self‑funded, unaffiliated with any sportsbook, and includes affiliate disclosures. The platform also offers paid plans for faster live pricing and advanced features, while maintaining a free snapshot board.
image: https://theoddsgap.com/static/og/og-lineshop.png
layout: provider
modified: '2026-11-26'
name: The Odds Gap
nav: Providers
network: true
overview: 'The Odds Gap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports Betting, Odds Comparison, and US Market.


  The The Odds Gap catalog on APIs.io includes 1 Spectral governance ruleset.


  The Odds Gap''s developer surface includes support, changelog, getting-started guide, API reference, documentation, engineering blog, pricing, and 12 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: The Odds Gap API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: theoddsgap-com-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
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
  name: The Odds Gap Domain Security
  slug: theoddsgap-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: theoddsgap-com
tags:
- Sports Betting
- Odds Comparison
- US Market
website: https://theoddsgap.com/
---

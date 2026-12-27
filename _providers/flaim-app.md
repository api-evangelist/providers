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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Flaim Fantasy connecting sports league data to AI models. Documentation is at https://flaim.app/docs. No machine‑readable contract was found; the docs are rendered as a JavaScript‑driven site.
  name: Flaim API
  slug: flaim-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/flaim-app/security/flaim-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flaim-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/flaim-app/llms/flaim-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flaim-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/flaim-app/well-known/flaim-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flaim-app-security.txt
- group: agent
  href: https://artifacts.apis.io/flaim-app/well-known/flaim-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flaim-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/flaim-app/hosts/flaim-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flaim-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/flaim-app/vendors/flaim-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flaim-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flaim.app/terms
- group: operate
  title: ''
  type: Support
  url: https://flaim.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flaim.app/privacy
- group: start
  title: ''
  type: Login
  url: https://flaim.app/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://flaim.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://flaim.app/docs/flaim
- group: auth
  href: https://artifacts.apis.io/flaim-app/security/flaim-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flaim-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flaim-app/security/flaim-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flaim-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flaim.app/
created: '2026-11-08'
description: Flaim Fantasy connects ESPN, Yahoo, and Sleeper fantasy leagues to leading AI models such as ChatGPT, Claude, Perplexity, Gemini, Grok, and Muse. It reads rosters, matchups, standings, available players, recent moves, league rules, and historical data, providing insights without modifying any league settings. The service is free, requires no subscription, and is built by Flaim Fantasy LLC, founded by Gerry. It aims to enhance fantasy sports experience through AI-driven analytics and conversation.
image: https://flaim.app/opengraph-image?5a13d1197c351199
layout: provider
modified: '2026-11-08'
name: Flaim Fantasy
nav: Providers
network: true
overview: 'Flaim Fantasy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fantasy Sports, Artificial Intelligence, ChatGPT, and ESPN.


  Flaim Fantasy''s developer surface includes support, documentation, getting-started guide, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 19.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flaim Fantasy Domain Security
  slug: flaim-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flaim Fantasy Vulnerability Disclosure
  slug: flaim-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flaim-app
tags:
- Company
- Fantasy Sports
- Artificial Intelligence
- ChatGPT
- ESPN
website: https://flaim.app/
---

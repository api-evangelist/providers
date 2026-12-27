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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://pop.in
- group: start
  title: ''
  type: SignUp
  url: https://play.pop.in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pop.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pop.in/privacy
- group: auth
  href: https://artifacts.apis.io/popin/security/popin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/popin/terms/popin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/popin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/popin/privacy/popin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/popin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/popin/eligibility/popin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/popin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/popin/ai-preferences/popin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/popin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/popin/data-license/popin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/popin-data-license.yml
created: '2026-07-17'
description: Pop.in is a consumer social gaming platform that connects people through real-time multiplayer games including Spades, Hearts, Dominoes, Liar's Dice, crosswords, Pop Quiz trivia, and Just Chatting. Delivered as iOS and Android apps plus a web play surface at play.pop.in, the service reports over 100M downloads and 20M active users with a 4.75+ average rating. The company is backed by 500 Global and was surfaced through its portfolio; it operates a purely consumer-facing product and publishes no public developer, API, or documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/popin.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pop.in over HTTP.
  name: Pop.in MCP Server
  slug: popin
modified: '2026-07-20'
name: Pop.in
nav: Providers
network: true
overview: 'Pop.in is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Gaming, Multiplayer, and Mobile.


  Pop.in''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/popin/popin-2026-09-02T151732.png
security:
- kind: domain-security
  name: Pop.in Domain Security
  slug: popin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: popin
tags:
- Company
- Social
- Gaming
- Multiplayer
- Mobile
- Consumer
- Entertainment
website: https://pop.in
---

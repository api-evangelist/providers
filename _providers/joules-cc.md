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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/joules-cc/llms/joules-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joules-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/joules-cc/hosts/joules-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joules-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/joules-cc/vendors/joules-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joules-cc-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.joules.cc/signin
- group: auth
  href: https://artifacts.apis.io/joules-cc/security/joules-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joules-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joules.cc/
- group: operate
  title: ''
  type: Support
  url: https://joules.cc/
- group: company
  title: ''
  type: Blog
  url: https://joules.cc/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joules.cc/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joules.cc/terms-of-service
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine-readable contract was found; openapi.json returned 404.
  evidence:
  - status: 404
    url: https://api.joules.cc/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: Joules is an AI-powered cycling coach that integrates with ChatGPT and Claude to provide personalized training plans, race scheduling, and adaptive coaching without requiring any hardware devices. Users can interview the AI to set goals, receive weekly plans, and adjust workouts on the fly, all within their chat interface. The service is currently in beta, offering free access while developing paid tiers for advanced features.
image: https://joules.cc/og-card.png
layout: provider
modified: '2026-11-13'
name: Joules
nav: Providers
network: true
overview: 'Joules is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coaching, Cycling, ChatGPT, and Claude.


  Joules'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joules-cc/joules-cc-2026-12-08T222014.png
security:
- kind: domain-security
  name: Joules Domain Security
  slug: joules-cc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: joules-cc
tags:
- Artificial Intelligence
- Coaching
- Cycling
- ChatGPT
- Claude
website: https://joules.cc/
---

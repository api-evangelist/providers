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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for ModCard services, referenced at https://api.modcard.fun/api
  name: ModCard API
  slug: modcard-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/modcard-fun/llms/modcard-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modcard-fun-llms.txt
- group: agent
  href: https://artifacts.apis.io/modcard-fun/well-known/modcard-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modcard-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/modcard-fun/hosts/modcard-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modcard-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/modcard-fun/vendors/modcard-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modcard-fun-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modcard.fun/terms
- group: operate
  title: ''
  type: Support
  url: https://www.modcard.fun/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modcard.fun/privacy
- group: start
  title: ''
  type: Login
  url: https://www.modcard.fun/sign-in
- group: auth
  href: https://artifacts.apis.io/modcard-fun/security/modcard-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modcard-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modcard.fun/
coverage:
  checked: '2026-11-18'
  detail: API endpoints require authentication, and the MCP endpoint returned 401.
  evidence:
  - status: 401
    url: https://api.modcard.fun/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-18'
description: ModCard offers personalized singing postcards and greeting cards that can be customized with messages, images, and music. Customers can browse a wide range of occasions such as birthdays, anniversaries, get‑well wishes, and more, selecting from various artistic styles. The platform provides an online storefront for creating and sending unique e‑cards and physical cards, emphasizing creative expression and digital sharing.
image: https://asset.modcard.fun/prod/hero/light/hands-1280.63024bd3.jpg
layout: provider
modified: '2026-11-18'
name: ModCard
nav: Providers
network: true
overview: 'ModCard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E‑cards, Personalized, Greeting Cards, and Digital Gifts.


  ModCard''s developer surface includes support and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: ModCard Domain Security
  slug: modcard-fun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: modcard-fun
tags:
- Company
- E‑cards
- Personalized
- Greeting Cards
- Digital Gifts
website: https://modcard.fun/
---

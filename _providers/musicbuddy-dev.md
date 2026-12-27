---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/musicbuddy-dev/plans/musicbuddy-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musicbuddy-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/musicbuddy-dev/llms/musicbuddy-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musicbuddy-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/musicbuddy-dev/well-known/musicbuddy-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musicbuddy-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/musicbuddy-dev/hosts/musicbuddy-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/musicbuddy-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/musicbuddy-dev/vendors/musicbuddy-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/musicbuddy-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://musicbuddy.dev/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://musicbuddy.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musicbuddy.dev/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://musicbuddy.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://musicbuddy.dev/pricing
- group: auth
  href: https://artifacts.apis.io/musicbuddy-dev/security/musicbuddy-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musicbuddy-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musicbuddy.dev
- group: docs
  title: ''
  type: Documentation
  url: https://musicbuddy.dev/llms.txt
coverage:
  checked: '2026-12-23'
  detail: No public API or developer documentation was found on musicbuddy.dev.
  evidence:
  - status: 200
    url: https://musicbuddy.dev/pricing.md
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: MusicBuddy.dev is a free browser‑based music practice companion offering a metronome with speed trainer, groove box in any key, A–B looper, practice log with streak tracking, and AI‑generated backing tracks. Users can switch languages, access 205 free AI credits, and enjoy a seamless, account‑free experience designed for musicians of all levels.
image: https://musicbuddy.dev/og.jpg
layout: provider
modified: '2026-12-23'
name: musicbuddy.dev
nav: Providers
network: true
overview: 'musicbuddy.dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Practice, Metronome, and Artificial Intelligence.


  musicbuddy.dev''s developer surface includes support, engineering blog, pricing, documentation, and 9 more developer resources.'
plans:
- name: musicbuddy.dev Plans Pricing
  plan_count: 6
  slug: musicbuddy-dev-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: musicbuddy.dev Domain Security
  slug: musicbuddy-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: musicbuddy-dev
tags:
- Company
- Music
- Practice
- Metronome
- Artificial Intelligence
- Free
website: https://musicbuddy.dev
---

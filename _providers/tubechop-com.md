---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tubechop-com/plans/tubechop-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tubechop-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tubechop-com/llms/tubechop-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tubechop-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tubechop-com/hosts/tubechop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tubechop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tubechop-com/vendors/tubechop-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tubechop-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tubechop-com/security/tubechop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tubechop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tubechop.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tubechop.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tubechop.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tubechop.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tubechop.com/register
- group: start
  title: ''
  type: Login
  url: https://tubechop.com/login
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://tubechop.com/mcp
  - status: 200
    url: https://tubechop.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: TubeChop provides a free online tool to cut and trim YouTube videos. Users paste a YouTube link, select start and end times, and generate a shareable clip link that plays the selected segment directly on YouTube. The service targets creators, educators, marketers, and teams needing quick video snippets without downloading files. It operates entirely in the browser, requiring no sign‑up, and emphasizes simplicity and privacy.
image: https://tubechop.com/images/tubechop-social.jpg
layout: provider
modified: '2026-11-27'
name: TubeChop
nav: Providers
network: true
overview: 'TubeChop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Tool, Free, Online, and YouTube.


  TubeChop''s developer surface includes pricing, signup flow, and 9 more developer resources.'
plans:
- name: TubeChop Plans Pricing
  plan_count: 2
  slug: tubechop-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: unknown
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
  name: TubeChop Domain Security
  slug: tubechop-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tubechop-com
tags:
- Video
- Tool
- Free
- Online
- YouTube
website: https://tubechop.com/
---

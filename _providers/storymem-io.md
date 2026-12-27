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
  href: https://artifacts.apis.io/storymem-io/plans/storymem-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storymem-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/storymem-io/llms/storymem-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storymem-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/storymem-io/well-known/storymem-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storymem-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/storymem-io/hosts/storymem-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/storymem-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/storymem-io/vendors/storymem-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/storymem-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storymem.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://storymem.io/support
- group: start
  title: ''
  type: SignUp
  url: https://storymem.io/sign-up?callbackUrl=%2Fbooks%3Fstart%3Dself
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storymem.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://storymem.io/pricing
- group: auth
  href: https://artifacts.apis.io/storymem-io/security/storymem-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storymem-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storymem.io
- group: docs
  title: ''
  type: Documentation
  url: https://storymem.io/llms.txt
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://storymem.io/mcp
  - status: 200
    url: https://storymem.io
  reason: partner-login
  state: gated
created: '2026-12-23'
description: StoryMem is a biography‑writing service that conducts voice interviews with individuals or parents, transforms their spoken words into structured chapters, and produces a print‑ready life‑story book. Users can start for free, answer guided questions, and customize the narrative before ordering a physical copy.
image: https://storymem.io/og.jpg
layout: provider
modified: '2026-12-23'
name: StoryMem
nav: Providers
network: true
overview: 'StoryMem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biography, Voice Interview, Book Publishing, Storytelling, and Free Trial.


  StoryMem''s developer surface includes support, signup flow, pricing, documentation, and 9 more developer resources.'
plans:
- name: StoryMem Plans Pricing
  plan_count: 9
  slug: storymem-io-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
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
  name: StoryMem Domain Security
  slug: storymem-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: storymem-io
tags:
- Biography
- Voice Interview
- Book Publishing
- Storytelling
- Free Trial
website: https://storymem.io
---

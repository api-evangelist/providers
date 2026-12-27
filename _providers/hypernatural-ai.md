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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at Hypernatural guides and getting started pages.
  name: Hypernatural API
  slug: hypernatural-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hypernatural-ai/plans/hypernatural-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypernatural-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hypernatural-ai/llms/hypernatural-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypernatural-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hypernatural-ai/well-known/hypernatural-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypernatural-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypernatural-ai/hosts/hypernatural-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypernatural-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypernatural-ai/vendors/hypernatural-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypernatural-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hypernatural.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://hypernatural.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypernatural.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hypernatural.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://hypernatural.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://hypernatural.ai/help/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://hypernatural.ai/guides
- group: auth
  href: https://artifacts.apis.io/hypernatural-ai/security/hypernatural-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypernatural-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypernatural.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hypernatural.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://hypernatural.ai/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Hypernatural builds AI-powered video creation tools that enable anyone to easily make professional‑looking videos. Their platform offers workflows, templates, and downloadable agents, aiming to democratize storytelling for creators, marketers, and businesses.
image: https://hypernatural.ai/assets/share-image-xl-Cn11D_Oz.jpg
layout: provider
modified: '2026-11-11'
name: Hypernatural
nav: Providers
network: true
overview: 'Hypernatural is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Creative, and Platform.


  Hypernatural''s developer surface includes support, pricing, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: Hypernatural Plans Pricing
  plan_count: 6
  slug: hypernatural-ai-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 26.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hypernatural-ai/hypernatural-ai-2026-12-08T215635.png
security:
- kind: domain-security
  name: Hypernatural Domain Security
  slug: hypernatural-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hypernatural-ai
tags:
- Company
- Artificial Intelligence
- Video
- Creative
- Platform
website: https://hypernatural.ai/
---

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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mindlify provides a visual thinking platform with AI features; public API specifications are not publicly available.
  name: Mindlify API
  slug: mindlify-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mindlify-co/plans/mindlify-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindlify-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mindlify-co/llms/mindlify-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindlify-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/mindlify-co/well-known/mindlify-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindlify-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/mindlify-co/hosts/mindlify-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mindlify-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/mindlify-co/vendors/mindlify-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mindlify-co-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://mindlify.co/login
- group: other
  title: ''
  type: Leadership
  url: https://mindlify.co/explore/leadership
- group: auth
  href: https://artifacts.apis.io/mindlify-co/security/mindlify-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindlify-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindlify.co/
- group: docs
  title: ''
  type: Documentation
  url: https://mindlify.co/what-is-mindlify
- group: commercial
  title: ''
  type: Pricing
  url: https://mindlify.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mindlify.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mindlify.co/terms
coverage:
  detail: Main site renders content via JavaScript, preventing automated discovery of API specifications.
  evidence:
  - status: 200
    url: https://mindlify.co/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Mindlify is a visual thinking platform that transforms notes, AI conversations, and research into interconnected knowledge maps. Users can capture ideas, organize them into mindspaces, and leverage AI assistants like Claude and ChatGPT to extract insights, create connections, and explore their thoughts. The service offers a free tier with limited mindspaces and AI interactions, as well as a premium plan with unlimited usage, targeting individuals and teams seeking to retain and build upon their collective thinking.
image: https://mindlify.co/opengraph-image?93f7257b8843086
layout: provider
modified: '2026-11-18'
name: Mindlify
nav: Providers
network: true
overview: 'Mindlify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Management, Artificial Intelligence, Productivity, Collaboration, and Software-as-a-Service.


  Mindlify''s developer surface includes documentation, pricing, and 11 more developer resources.'
plans:
- name: Mindlify Plans Pricing
  plan_count: 2
  slug: mindlify-co-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 19.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mindlify Domain Security
  slug: mindlify-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mindlify-co
tags:
- Knowledge Management
- Artificial Intelligence
- Productivity
- Collaboration
- Software-as-a-Service
website: https://mindlify.co/
---

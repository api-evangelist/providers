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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/scrappycoco-ai/well-known/scrappycoco-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrappycoco-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrappycoco-ai/hosts/scrappycoco-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrappycoco-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrappycoco-ai/vendors/scrappycoco-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrappycoco-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scrappycoco-ai/security/scrappycoco-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrappycoco-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scrappycoco.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.scrappycoco.ai/app
- group: docs
  title: ''
  type: Documentation
  url: https://www.scrappycoco.ai/app
- group: start
  title: ''
  type: GettingStarted
  url: https://www.scrappycoco.ai/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.scrappycoco.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scrappycoco.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scrappycoco.ai/privacy
coverage:
  checked: '2026-11-24'
  detail: No public API specifications or documentation were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://api.scrappycoco.ai/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: Coco provides an AI-powered team of specialist agents that help businesses automate tasks such as lead generation, market research, and content creation. Users can select agents like Sales VP, Recruiter, or SEO Strategist, each equipped with premium business data and web search capabilities. The platform offers subscription plans with usage credits, allowing flexible scaling of AI assistance. Coco emphasizes privacy, security, and a sandboxed environment where agents operate within defined skill boundaries.
image: https://scrappycoco.ai/coco/assets/og.jpg
layout: provider
modified: '2026-11-23'
name: Coco
nav: Providers
network: true
overview: 'Coco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, B2B Data, and Growth Tools.


  Coco''s developer surface includes documentation, getting-started guide, support, and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.67
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Coco Domain Security
  slug: scrappycoco-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: scrappycoco-ai
tags:
- AI Agents
- B2B Data
- Growth Tools
website: https://www.scrappycoco.ai/
---

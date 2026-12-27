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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SEOcrawl AI provides an API for AI‑powered visibility tracking, including endpoints for SEO audits, AI‑generated insights, and marketing utilities.
  name: SEOcrawl API
  slug: seocrawl-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/seocrawl-ai/llms/seocrawl-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seocrawl-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/seocrawl-ai/well-known/seocrawl-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seocrawl-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/seocrawl-ai/hosts/seocrawl-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seocrawl-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/seocrawl-ai/vendors/seocrawl-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seocrawl-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.seocrawl.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://seocrawl.ai/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.seocrawl.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://seocrawl.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://seocrawl.ai/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SEOcrawl
- group: auth
  href: https://artifacts.apis.io/seocrawl-ai/security/seocrawl-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seocrawl-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seocrawl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://seocrawl.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://seocrawl.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://seocrawl.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://seocrawl.ai/contact
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation.
  evidence:
  - status: 404
    url: https://api.seocrawl.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SEOcrawl AI provides AI‑powered visibility tracking for brands across large language model chat interfaces such as ChatGPT, Claude, Gemini and Perplexity. Their platform offers prompt‑tracking, AI‑generated SEO audits, free tools like AEO checking and robot‑bot detection, and a suite of marketing utilities to measure and improve how AI assistants cite your content. By integrating with major LLMs, SEOcrawl AI helps businesses understand and optimize their presence in AI‑driven search results.
image: https://seocrawl.ai/og-image.png
layout: provider
modified: '2026-11-24'
name: SEOcrawl AI
nav: Providers
network: true
overview: 'SEOcrawl AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Marketing, Visibility, and LLM.


  SEOcrawl AI''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 21.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SEOcrawl AI Domain Security
  slug: seocrawl-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seocrawl-ai
tags:
- Artificial Intelligence
- SEO
- Marketing
- Visibility
- LLM
website: https://seocrawl.ai/
---

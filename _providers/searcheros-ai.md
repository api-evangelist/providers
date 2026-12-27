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
- description: API documented on the Searcher OS site, but no machine‑readable contract was found.
  name: Searcher OS API
  slug: searcher-os-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/searcheros-ai/plans/searcheros-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/searcheros-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/searcheros-ai/security/searcheros-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/searcheros-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/searcheros-ai/llms/searcheros-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/searcheros-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/searcheros-ai/well-known/searcheros-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/searcheros-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/searcheros-ai/well-known/searcheros-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/searcheros-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/searcheros-ai/hosts/searcheros-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searcheros-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/searcheros-ai/vendors/searcheros-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/searcheros-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://searcheros.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://searcheros.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searcheros.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://searcheros.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://searcheros.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://searcheros.ai/team
- group: start
  title: ''
  type: GettingStarted
  url: https://searcheros.ai/help/getting-started
- group: company
  title: ''
  type: Blog
  url: https://searcheros.ai/blog
- group: auth
  href: https://artifacts.apis.io/searcheros-ai/security/searcheros-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/searcheros-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/searcheros-ai/security/searcheros-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searcheros-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searcheros.ai/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec was discoverable on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.searcheros.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Searcher OS provides deal sourcing software for business acquisitions, offering AI-driven pipeline management, off‑market outreach, and financial analysis tools for solo searchers, search funds, micro‑PE firms, and family offices. The platform aggregates listings from hundreds of broker sites, enriches them with AI‑CIM analysis, SBA loan calculators, and custom scraping, delivering real‑time deal feeds and comprehensive acquisition workflows. Free plans give delayed listings, while paid tiers unlock fresh data, advanced tools, and priority support, all with transparent subscription pricing and no success‑fee.
image: https://searcheros.ai/opengraph-image
layout: provider
modified: '2026-11-23'
name: Searcher OS
nav: Providers
network: true
overview: 'Searcher OS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Deal Sourcing, Business Acquisition, AI Tools, Software-as-a-Service, and Small Business.


  Searcher OS''s developer surface includes support, pricing, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: Searcher OS Plans Pricing
  plan_count: 5
  slug: searcheros-ai-plans-pricing
random_paper: 38
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 24.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.66
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 18.6
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Searcher OS Domain Security
  slug: searcheros-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Searcher OS Vulnerability Disclosure
  slug: searcheros-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: searcheros-ai
tags:
- Deal Sourcing
- Business Acquisition
- AI Tools
- Software-as-a-Service
- Small Business
website: https://searcheros.ai/
---

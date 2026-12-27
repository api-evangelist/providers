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
api_count: 1
apis:
- description: Nobi provides a conversational AI search assistant for ecommerce sites, with programmable JavaScript API components and integration guides.
  name: Nobi API
  slug: nobi-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nobi-ai/plans/nobi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nobi-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nobi-ai/changelog/nobi-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nobi-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/nobi-ai/llms/nobi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nobi-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nobi-ai/hosts/nobi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nobi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nobi-ai/vendors/nobi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nobi-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nobi.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.nobi.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nobi.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nobi.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nobi.ai/references/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nobi.ai/getting-started/previewing-nobi/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nobi.ai/
- group: auth
  href: https://artifacts.apis.io/nobi-ai/security/nobi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nobi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nobi.ai/
coverage:
  checked: '2026-11-19'
  detail: Docs site renders content via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.nobi.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Nobi provides modern, semantic site search powered by AI, helping ecommerce brands convert more visitors by understanding shopper intent. The platform offers a searchable assistant, MCP server for AI agents, and tools like ask_question and book_demo. Operated by Locusive, Inc., Nobi aims to replace outdated keyword search with intelligent, context-aware results across online stores.
image: https://nobi.ai/og-image.png
layout: provider
modified: '2026-11-19'
name: Nobi
nav: Providers
network: true
overview: 'Nobi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Search, Artificial Intelligence, E-Commerce, and Site Search.


  Nobi''s developer surface includes changelog, signup flow, pricing, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Nobi Plans Pricing
  plan_count: 12
  slug: nobi-ai-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 22.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nobi Domain Security
  slug: nobi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nobi-ai
tags:
- Company
- Search
- Artificial Intelligence
- E-Commerce
- Site Search
website: https://nobi.ai/
---

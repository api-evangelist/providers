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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/memoir/security/memoir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memoir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trymemoir.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trymemoir.ai/pricing/
- group: commercial
  href: https://artifacts.apis.io/memoir/plans/memoir-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memoir-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/memoir/llms/memoir-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memoir-llms.txt
- group: start
  title: ''
  type: Login
  url: https://www.trymemoir.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trymemoir.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trymemoir.ai/privacy/
- group: operate
  title: ''
  type: Support
  url: mailto:maanav@trymemoir.ai
coverage:
  checked: '2026-08-13'
  detail: 'Memoir ships an end-user marketing SaaS only — there is no developer surface of any kind: www.trymemoir.ai/developers, /docs, /api-docs and /llms.txt all return 404 from the Vercel SPA, and the single backend host api.trymemoir.ai answers every path, including /openapi.json, /graphql, /mcp and /.well-known/*, with a blanket HTTP 401 {"detail":"Not signed in"}.'
  evidence:
  - status: 404
    url: https://www.trymemoir.ai/developers
  - status: 404
    url: https://www.trymemoir.ai/llms.txt
  - status: 401
    url: https://api.trymemoir.ai/openapi.json
  - status: 401
    url: https://api.trymemoir.ai/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Memoir, operated by Tachyon Labs, Inc., is an AI-powered marketing automation platform in Y Combinator''s Spring 2026 batch, founded in 2026 by Maanav Agrawal and Jason Zhan. It connects to the systems where product work happens — GitHub, Linear and Slack on every plan, plus Jira, Notion, Google Docs, Drive and CRM on higher tiers — and turns shipped product updates into multi-channel marketing content: social posts, blog posts, changelogs, launch pages, ads, demo videos and customer updates generated in the company''s brand voice and routed through human approval. The product is organized around "Memory" (Atlas) for building context about a company and "Motion" (market-motion) for producing and distributing content as teams ship features. Published customers include Datost, Smol Machines, TraceRoot and Zatanna. Pricing is published at three tiers — Starter $300/mo, Scale $1,500/mo and a custom Enterprise tier — all sold through a demo conversation rather than self-serve checkout.
  Memoir is a marketing SaaS product with no developer program: it exposes only a private session- authenticated backend (api.trymemoir.ai answers every path, including /.well-known/*, with HTTP 401 "Not signed in") and publishes no public API, developer portal, API reference, machine-readable specification, SDK, CLI or MCP server.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/memoir.png
layout: provider
modified: '2026-08-13'
name: Memoir
nav: Providers
network: true
overview: 'Memoir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Marketing Automation, Artificial Intelligence, and Content Generation.


  Memoir''s developer surface includes pricing, support, and 7 more developer resources.'
plans:
- name: Memoir Plans Pricing
  plan_count: 3
  slug: memoir-plans-pricing
random_paper: 9
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memoir/memoir-2026-08-07T172457.png
security:
- kind: domain-security
  name: Memoir Domain Security
  slug: memoir-domain-security
  summary_line: TLSv1.3 · HSTS
slug: memoir
tags:
- Company
- Marketing
- Marketing Automation
- Artificial Intelligence
- Content Generation
- Developer Marketing
- Software-as-a-Service
- Y Combinator
website: https://www.trymemoir.ai/
---

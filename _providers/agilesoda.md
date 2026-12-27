---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/agilesoda/security/agilesoda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agilesoda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agilesoda.ai/
- group: docs
  title: ''
  type: Documentation
  url: http://docs.agilesoda.ai/agiledocs_ko
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgileSoda
- group: operate
  title: ''
  type: Support
  url: https://agilesoda.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agilesoda
- group: company
  title: ''
  type: Careers
  url: https://agilesoda.ai/company?tab=careers
- group: company
  title: ''
  type: News
  url: https://agilesoda.ai/resources?tab=news
- group: company
  title: ''
  type: InvestorRelations
  url: https://agilesoda.ai/ir
- group: commercial
  title: ''
  type: LegalNotice
  url: https://agilesoda.ai/ethics
- group: agent
  href: https://artifacts.apis.io/agilesoda/llms/agilesoda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agilesoda-llms.txt
- group: build
  href: https://artifacts.apis.io/agilesoda/packages/agilesoda-packages.yml
  title: ''
  type: Packages
  url: packages/agilesoda-packages.yml
- group: commercial
  href: https://artifacts.apis.io/agilesoda/plans/agilesoda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agilesoda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agilesoda/rate-limits/agilesoda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agilesoda-rate-limits.yml
coverage:
  checked: '2026-09-12'
  detail: AgileSoDA's documentation portal at docs.agilesoda.ai publicly lists a ModelServant "API Guide" and a Developer's Guide for each of its five documented products, but every one of those pages returns the portal's username/password sign-on form instead of content, so the only API contract the company publishes is readable only by existing customers.
  evidence:
  - status: 200
    url: http://docs.agilesoda.ai/agiledocs_ko
  - status: 200
    url: http://docs.agilesoda.ai/msvt_api_v100
  - status: 200
    url: http://docs.agilesoda.ai/twreader_develop_v220
  - status: 404
    url: https://agilesoda.ai/openapi.json
  - status: 404
    url: https://agilesoda.ai/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-09-12'
description: 'AgileSoDA (애자일소다) is a Seoul-based enterprise AI software company founded in April 2015, whose name combines "Agility" with "Software Defined AI". It builds agentic AI systems that automate and optimize complex business decisions for Korean enterprises across insurance, banking, manufacturing and the public sector. Its current line is organized around the JT (Just Type) platform — JT Foundry for deploying and operating agents, JT Solution, Agentic OCR (ETL with VLM), Agentic RAG, Agentic Ops, the insurance-document extractor InsuDoc, Ground Forge for automated data annotation and a vibe-coding UI Package — alongside earlier products SparklingSoDA, BakingSoDA (reinforcement-learning decision agents), TwinDoc, TwinReader OCR and ModelServant. The company was named a Gartner Cool Vendor in 2024. Software is delivered as licensed, customer-deployed enterprise systems rather than a public cloud API: AgileSoDA publishes a product documentation portal at docs.agilesoda.ai that includes
  a ModelServant API Guide and per-product Developer''s Guides, but every guide sits behind a login, and no public OpenAPI, SDK, package or self-service developer program was found.'
image: https://agilesoda.ai/images/logo/logo_OG.png
layout: provider
modified: '2026-09-12'
name: AgileSoDA
nav: Providers
network: true
overview: 'AgileSoDA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Machine Learning, and Enterprise Software.


  AgileSoDA''s developer surface includes documentation, support, product news, and 11 more developer resources.'
plans:
- name: AgileSoDA Plans Pricing
  plan_count: 0
  slug: agilesoda-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: AgileSoDA Rate Limits
  slug: agilesoda-rate-limits
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 16.6
      score: 0.9
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agilesoda/agilesoda-2026-10-11T093119.png
security:
- kind: domain-security
  name: AgileSoDA Domain Security
  slug: agilesoda-domain-security
  summary_line: TLSv1.3
slug: agilesoda
tags:
- Company
- Artificial Intelligence
- AI Agents
- Machine Learning
- Enterprise Software
- Document Processing
- Optical Character Recognition
- RAG
- Reinforcement Learning
- Insurance
- South Korea
website: https://agilesoda.ai/
---

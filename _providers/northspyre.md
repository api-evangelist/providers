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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.northspyre.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.northspyre.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.northspyre.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northspyre.com/privacypolicy
- group: company
  title: ''
  type: Blog
  url: https://www.northspyre.com/blog
- group: start
  title: ''
  type: Login
  url: https://login.northspyre.com/
- group: operate
  title: ''
  type: Support
  url: https://app.northspyre.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.northspyre.com/soc-2-northspyre-compliance
- group: auth
  href: https://artifacts.apis.io/northspyre/security/northspyre-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/northspyre-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/northspyre/security/northspyre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northspyre-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/northspyre/llms/northspyre-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northspyre-llms.txt
- group: other
  href: https://artifacts.apis.io/northspyre/privacy/northspyre-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/northspyre-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/northspyre/compliance/northspyre-compliance.yml
  title: ''
  type: Attestations
  url: compliance/northspyre-compliance.yml
created: '2026-07-17'
description: Northspyre is a real estate development management platform that gives owners, developers, and project teams an end-to-end system for managing deals, projects, and portfolios across the full development lifecycle — acquisition, early planning, pre-development, construction, and stabilization. It unifies siloed project data and automates routine work with tools for financial modeling and deal pipeline management, budget and cost control, vendor procurement and management, forecasting, portfolio analytics, and investor and lender reporting. Northspyre is delivered as a hosted SaaS application and is SOC 2 Type II certified. It exposes no public developer API surface at this time; this profile captures the company's public identity, compliance posture, and domain security.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/northspyre.png
layout: provider
modified: '2026-10-06'
name: Northspyre
nav: Providers
network: true
overview: 'Northspyre is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Real Estate Development, Project Management, and Construction.


  Northspyre''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/northspyre/northspyre-2026-08-07T185526.png
security:
- kind: domain-security
  name: Northspyre Domain Security
  slug: northspyre-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Northspyre Trust Center
  slug: northspyre-trust-center
  summary_line: SOC 2
slug: northspyre
tags:
- Company
- Real Estate
- Real Estate Development
- Project Management
- Construction
- Cost Management
- Portfolio Analytics
- PropTech
- Software-as-a-Service
website: https://www.northspyre.com/
---

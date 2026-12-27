---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  href: https://artifacts.apis.io/resquared/plans/resquared-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resquared-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/resquared/llms/resquared-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resquared-llms.txt
- group: other
  href: https://artifacts.apis.io/resquared/hosts/resquared-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/resquared-hosts.yml
- group: build
  href: https://artifacts.apis.io/resquared/integrations/resquared-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/resquared-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/resquared/vendors/resquared-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/resquared-vendors.yml
- group: auth
  href: https://artifacts.apis.io/resquared/security/resquared-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resquared-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://re2.ai
- group: company
  title: ''
  type: Blog
  url: https://re2.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://re2.ai/how-it-works/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://re2.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://re2.ai/privacy-terms
- group: operate
  title: ''
  type: HelpCenter
  url: https://learn.re2.ai/
- group: start
  title: ''
  type: Login
  url: https://app.re2.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/resquared
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@resquaredchannel
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://re2.ai/privacy-terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app-v2.re2.ai/api/mcp
  - status: 200
    url: http://re2.ai
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Resquared, Inc. (re2.ai) is a San Francisco, Y Combinator-backed AI prospecting platform for teams that sell to local businesses, chiefly retail commercial real estate leasing teams, brokers and landlords looking for tenants, plus business brokers and small-business lenders. It combines a database of verified US and Canadian local businesses, AI-written personalised email outreach and a managed sending network. It publishes no public developer API; the product is the web app at app.re2.ai.
image: https://re2.ai/assets/resquared-og.png
layout: provider
modified: '2026-12-23'
name: Resquared
nav: Providers
network: true
overview: 'Resquared is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Local Business Database, AI Outreach, Prospecting, Email Deliverability, and Commercial Real Estate.


  Resquared''s developer surface includes engineering blog, getting-started guide, pricing, YouTube channel, and 12 more developer resources.'
plans:
- name: Resquared Plans Pricing
  plan_count: 1
  slug: resquared-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resquared Domain Security
  slug: resquared-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resquared
tags:
- Local Business Database
- AI Outreach
- Prospecting
- Email Deliverability
- Commercial Real Estate
- Retail Leasing
- Service Providers
- Marketing
website: https://re2.ai
---

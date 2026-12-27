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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getcleed-com/plans/getcleed-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcleed-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getcleed-com/llms/getcleed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcleed-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getcleed-com/mcp/getcleed-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getcleed-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getcleed-com/well-known/getcleed-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcleed-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcleed-com/hosts/getcleed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcleed-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcleed-com/vendors/getcleed-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcleed-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getcleed.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getcleed.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getcleed.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.getcleed.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.getcleed.com/blog
- group: auth
  href: https://artifacts.apis.io/getcleed-com/security/getcleed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcleed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcleed.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://getcleed.com/api/mcp
  - status: null
    url: https://www.getcleed.com/api/mcp
  - status: 200
    url: https://getcleed.com/
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: Getcleed offers an AI‑driven sales agent that discovers B2B prospects, scores them against an ideal customer profile, and drafts personalized outreach messages. The platform monitors LinkedIn and other signals such as funding, hiring, and product launches to identify buying intent, then sends the first line via email or LinkedIn and tracks replies into the user’s calendar. It integrates with multiple CRMs, Slack, a public API and an MCP server to automate the lead‑to‑meeting workflow.
image: https://www.getcleed.com/images/og-getcleed.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.getcleed.com requiring an API key.
  name: getcleed-com MCP Server
  slug: getcleed-com-mcp-yml
modified: '2026-11-09'
name: getcleed-com
nav: Providers
network: true
overview: 'getcleed-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sales Automation, AI Outreach, and CRM Integration.


  getcleed-com''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: getcleed-com Plans Pricing
  plan_count: 2
  slug: getcleed-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getcleed-com/getcleed-com-2026-12-08T212019.png
security:
- kind: domain-security
  name: getcleed-com Domain Security
  slug: getcleed-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getcleed-com
tags:
- Sales Automation
- AI Outreach
- CRM Integration
website: https://getcleed.com/
---

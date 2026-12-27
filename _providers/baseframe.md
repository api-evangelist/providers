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
    mcp_server: verified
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/baseframe/security/baseframe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baseframe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baseframe.co
- group: company
  title: ''
  type: Blog
  url: https://baseframe.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://baseframe.co/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://baseframe.co/sign-in
- group: operate
  title: ''
  type: Support
  url: https://baseframe.co/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baseframe.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baseframe.co/privacy
- group: agent
  href: https://artifacts.apis.io/baseframe/llms/baseframe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baseframe-llms.txt
created: '2026-07-17'
description: BaseFrame (baseframe.co) is a Y Combinator (W26) startup building an AI workflow discovery platform for teams and small businesses. Its privacy-first desktop application analyzes historical work patterns across email, documents, Slack, calendar, browser activity, and files using on-device local models to identify high-value, repetitive tasks and recommend concrete AI automations, then helps users set them up in the tools they already use. BaseFrame publishes no public developer API, SDKs, or OpenAPI at this time; it is a consumer/desktop product with SaaS integrations (Gmail, Slack, HubSpot, Salesforce, Google Sheets, Office 365, Jira). Founded in 2025 by Anshul Paul and Vaibhav Agrawal.
image: https://baseframe.co/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.baseframe.co over HTTP.
  name: Baseframe MCP Server
  slug: baseframe
modified: '2026-07-18'
name: Baseframe
nav: Providers
network: true
overview: 'Baseframe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Workflow Discovery, and Productivity.


  Baseframe''s developer surface includes engineering blog, pricing, signup flow, support, and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.88
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baseframe/baseframe-2026-07-25T202428.png
security:
- kind: domain-security
  name: Baseframe Domain Security
  slug: baseframe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: baseframe
tags:
- Company
- Artificial Intelligence
- Automation
- Workflow Discovery
- Productivity
- Process Mining
- Desktop Application
- Y Combinator
website: https://baseframe.co
---

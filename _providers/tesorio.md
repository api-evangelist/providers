---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/tesorio/security/tesorio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesorio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tesorio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.tesorio.com/
- group: operate
  title: ''
  type: Support
  url: https://help.tesorio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tesorio.com/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.tesorio.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tesorio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tesorio.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tesorio
- group: agent
  href: https://artifacts.apis.io/tesorio/mcp/tesorio-mcp.yml
  title: Tesorio MCP Server
  type: MCPServer
  url: mcp/tesorio-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tesorio/authentication/tesorio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tesorio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tesorio/security/tesorio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tesorio-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.tesorio.com/
- group: agent
  href: https://artifacts.apis.io/tesorio/llms/tesorio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesorio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tesorio/terms/tesorio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tesorio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tesorio/privacy/tesorio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tesorio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tesorio/eligibility/tesorio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tesorio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tesorio/data-license/tesorio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tesorio-data-license.yml
created: '2026-07-17'
description: Tesorio is an AI-powered financial operations platform that automates accounts receivable, accelerates cash flow, and gives finance teams intelligent tools to manage collections, forecasting, and payment workflows. It connects to ERP, CRM, and payment systems (NetSuite, Sage Intacct, Workday, Zuora, Salesforce, Stripe and more), matches incoming payments to open invoices, drafts AI follow-up emails, extracts payment promises, and predicts pay dates so treasury, AR, and FP&A teams can reduce days sales outstanding. Tesorio exposes a hosted Model Context Protocol (MCP) server so AI tools like Claude, ChatGPT, and Cursor can query live Tesorio data. Founded via Y Combinator.
image: https://www.tesorio.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tesorio.com over HTTP.
  name: Tesorio MCP Server
  slug: tesorio
modified: '2026-07-21'
name: Tesorio
nav: Providers
network: true
overview: 'Tesorio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Operations, Accounts Receivable, Cash Flow, and Collection.


  Tesorio''s developer surface includes documentation, support, engineering blog, authentication, and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 23.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tesorio/tesorio-2026-09-02T163211.png
security:
- kind: authentication
  name: Tesorio Authentication
  slug: tesorio-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tesorio Domain Security
  slug: tesorio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tesorio Trust Center
  slug: tesorio-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2
slug: tesorio
tags:
- Company
- Financial Operations
- Accounts Receivable
- Cash Flow
- Collection
- Treasury
- Fintech
- MCP
website: https://www.tesorio.com/
---

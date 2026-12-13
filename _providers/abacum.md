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
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.6
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.abacum.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.abacum.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.abacum.ai/company/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.abacum.ai/demo
- group: start
  title: ''
  type: Login
  url: https://app.abacum.io/app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abacum.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.abacum.ai/product/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.abacum.ai/
- group: auth
  href: https://artifacts.apis.io/abacum/security/abacum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abacum-domain-security.yml
- group: other
  href: https://artifacts.apis.io/abacum/privacy/abacum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abacum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abacum/compliance/abacum-compliance.yml
  title: ''
  type: Attestations
  url: compliance/abacum-compliance.yml
created: '2026-07-17'
description: Abacum is an AI-native financial planning and analysis (FP&A) platform built for CFOs and finance teams to connect financial data, automate planning and reporting, and align cross-functional teams. It unifies budgeting and forecasting, headcount and revenue planning, scenario modeling, investor and board reporting, and P&L / balance-sheet / cash-flow roll-ups, with 700+ prebuilt integrations across ERP and accounting systems (NetSuite, Sage Intacct, QuickBooks, Xero, Dynamics 365), HRIS and payroll (Workday, Rippling, BambooHR, Gusto, Deel), CRM (Salesforce, HubSpot), billing (Stripe, Chargebee, Maxio), and data warehouses (Snowflake, BigQuery, Databricks). An Excel connector and embedded workflows keep planning models and actuals in sync. Abacum surfaced in the API Evangelist network as a portfolio company of Creandum and Scale Venture Partners.
image: https://framerusercontent.com/images/Xlv87HIlTj3ncQi5jZqYzXOo0.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.abacum.ai over HTTP.
  name: Abacum MCP Server
  slug: abacum
modified: '2026-07-17'
name: Abacum
nav: Providers
network: true
overview: 'Abacum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, FP&A, Financial Planning, and Finance.


  Abacum''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abacum/abacum-2026-07-25T181333.png
security:
- kind: domain-security
  name: Abacum Domain Security
  slug: abacum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Abacum Trust Center
  slug: abacum-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: abacum
tags:
- Company
- Software-as-a-Service
- FP&A
- Financial Planning
- Finance
- Budgeting
- Forecasting
- CFO
- Reporting
- Integration
website: https://www.abacum.ai/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zenskar's REST API for billing, contracts, usage metering, invoicing, payments, credit notes, and accounting/revenue recognition (166+ documented operations).
  name: Zenskar API
  slug: zenskar-api
artifact_total: 5
asyncapis:
- description: ''
  name: Zenskar Webhooks
  slug: zenskar-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://zenskar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zenskar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zenskar.com/docs/introduction-to-zenskar
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zenskar.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zenskar.com/docs/quickstart-guide
- group: auth
  href: https://artifacts.apis.io/zenskar/authentication/zenskar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenskar-authentication.yml
- group: design
  href: https://artifacts.apis.io/zenskar/conventions/zenskar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenskar-conventions.yml
- group: design
  href: https://artifacts.apis.io/zenskar/conventions/zenskar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zenskar-conventions.yml
- group: agent
  href: https://artifacts.apis.io/zenskar/mcp/zenskar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zenskar-mcp.yml
- group: design
  href: https://artifacts.apis.io/zenskar/asyncapi/zenskar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zenskar-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zenskar/conformance/zenskar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenskar-conformance.yml
- group: design
  href: https://artifacts.apis.io/zenskar/data-model/zenskar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zenskar-data-model.yml
- group: agent
  href: https://artifacts.apis.io/zenskar/llms/zenskar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenskar-llms.txt
- group: auth
  href: https://artifacts.apis.io/zenskar/security/zenskar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenskar-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.zenskar.com/
- group: company
  title: ''
  type: Blog
  url: https://zenskar.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zenskar.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.zenskar.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zenskar.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zenskar.com/privacy
- group: commercial
  href: https://artifacts.apis.io/zenskar/terms/zenskar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zenskar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zenskar/privacy/zenskar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zenskar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zenskar/compliance/zenskar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zenskar-compliance.yml
- group: other
  href: https://artifacts.apis.io/zenskar/eligibility/zenskar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zenskar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zenskar/ai-preferences/zenskar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zenskar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zenskar/data-license/zenskar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zenskar-data-license.yml
created: '2026-07-17'
description: Zenskar is an AI-native revenue automation and usage-based billing platform for SaaS and subscription businesses. Its order-to-cash suite covers contracts, flexible pricing models, usage metering, invoicing, payments, collections, credit notes, and revenue recognition/accounting, exposed through a REST API (api.zenskar.com), an official hosted Model Context Protocol (MCP) server with 103 tools, webhook alerts, and 100+ data, ERP, and CRM integrations including Stripe, Salesforce, NetSuite, QuickBooks, BigQuery, and Snowflake. It is built to replace finance spreadsheets and manual billing workarounds for finance teams.
image: https://zenskar.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 103 tools listed.
  name: Zenskar MCP Server
  slug: zenskar
modified: '2026-07-21'
name: Zenskar
nav: Providers
network: true
overview: 'Zenskar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Billing, Usage-Based Billing, and Revenue Automation.


  The Zenskar catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Zenskar''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, signup flow, and 19 more developer resources.'
random_paper: 6
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 37.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 71.7
    operational_transparency: 7.1
  previous_composite: 39.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenskar/zenskar-2026-08-17T083046.png
security:
- kind: authentication
  name: Zenskar Authentication
  slug: zenskar-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Zenskar Domain Security
  slug: zenskar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zenskar
tags:
- Company
- Cloud
- Billing
- Usage-Based Billing
- Revenue Automation
- Subscription Management
- Revenue Recognition
- Invoicing
- Fintech
- Order-to-Cash
- MCP
website: https://zenskar.com/
---

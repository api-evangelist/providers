---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/supper/plans/supper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supper-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.supper.co/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.supper.co/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.supper.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.supper.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.supper.co/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.supper.co/pricing-2
- group: start
  title: ''
  type: SignUp
  url: https://app.supper.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.supper.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.supper.co/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.supper.co/resources
- group: agent
  href: https://artifacts.apis.io/supper/mcp/supper-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/supper-mcp.yml
- group: auth
  href: https://artifacts.apis.io/supper/authentication/supper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supper-authentication.yml
- group: agent
  href: https://artifacts.apis.io/supper/well-known/supper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supper-well-known.yml
- group: design
  href: https://artifacts.apis.io/supper/conventions/supper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supper-conventions.yml
- group: design
  href: https://artifacts.apis.io/supper/conformance/supper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supper-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.supper.co/security
- group: auth
  href: https://artifacts.apis.io/supper/security/supper-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/supper-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/supper/security/supper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supper-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/supper/llms/supper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supper-llms.txt
- group: commercial
  href: https://artifacts.apis.io/supper/terms/supper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supper/privacy/supper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supper/compliance/supper-compliance.yml
  title: ''
  type: Attestations
  url: compliance/supper-compliance.yml
- group: other
  href: https://artifacts.apis.io/supper/eligibility/supper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supper-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/supper/data-license/supper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supper-data-license.yml
created: '2026-07-17'
description: Supper is an AI data agent for high-growth companies that connects a company's data, cleans it, and maps its business language so teams can answer critical questions in plain English within minutes. Supper reads from the customer's warehouse (Snowflake, BigQuery, Postgres, Redshift) and SaaS tools (CRM, ERP, marketing, product, payments) over a read-only connection, builds a verified semantic model, and exposes a hosted, OAuth-secured MCP server so any MCP-compatible AI assistant such as Claude can query that data via natural language and return dashboards and answers grounded in that model.
image: https://cdn.prod.website-files.com/6878f348cb0839fd6dc7599d/6892361798f9bef9d3c1a4a1_supper-open-graph%20(1).jpg
layout: provider
mcp_servers:
- description: Supper exposes a hosted, remote MCP server so any MCP-compatible AI assistant (Claude, Claude Code, etc.) can query a company's connected data in natural language, grounded in Supper's semantic model.
  name: Supper MCP Server
  slug: supper
modified: '2026-10-06'
name: Supper
nav: Providers
network: true
overview: 'Supper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Analytics, Artificial Intelligence, and MCP.


  Supper''s developer surface includes engineering blog, documentation, API reference, pricing, signup flow, authentication, and 19 more developer resources.'
plans:
- name: Supper Plans Pricing
  plan_count: 6
  slug: supper-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 26.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.15
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 28.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supper/supper-2026-09-02T161300.png
security:
- kind: authentication
  name: Supper Authentication
  slug: supper-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Supper Domain Security
  slug: supper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Supper Trust Center
  slug: supper-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: supper
tags:
- Company
- Data
- Analytics
- Artificial Intelligence
- MCP
- Business Intelligence
- Semantic Layer
- Data Agent
website: https://www.supper.co
---

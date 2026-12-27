---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_tool_quality: full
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted MCP server that lets AI assistants query a manufacturer's Prox workspace (products, knowledge trees, wiki nodes) grounded in their manuals and make attributed, version-controlled edits. OAuth 2
  name: Prox MCP Connector
  slug: prox-mcp-connector
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/prox/plans/prox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prox-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://useprox.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://useprox.com/docs/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://useprox.com/docs/mcp
- group: agent
  href: https://artifacts.apis.io/prox/mcp/prox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prox-mcp.yml
- group: auth
  href: https://artifacts.apis.io/prox/authentication/prox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prox/scopes/prox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/prox-scopes.yml
- group: agent
  href: https://artifacts.apis.io/prox/well-known/prox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prox-well-known.yml
- group: auth
  href: https://artifacts.apis.io/prox/security/prox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prox/security/prox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prox-trust-center.yml
- group: design
  href: https://artifacts.apis.io/prox/conventions/prox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prox-conventions.yml
- group: agent
  href: https://artifacts.apis.io/prox/llms/prox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prox-llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://useprox.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://signin.useprox.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useprox.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useprox.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:info@useprox.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prox-inc/
- group: commercial
  href: https://artifacts.apis.io/prox/terms/prox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prox/privacy/prox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prox/compliance/prox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prox-compliance.yml
- group: other
  href: https://artifacts.apis.io/prox/eligibility/prox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prox/ai-preferences/prox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prox/data-license/prox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prox-data-license.yml
created: '2026-07-17'
description: Prox is the AI product specialist for manufacturers of complex physical products. It grounds answers in a company's own manuals and catalogs, cites them to the page, and deploys everywhere customers, dealers, and field technicians already work, including a hosted Model Context Protocol (MCP) connector for ChatGPT, Claude, Copilot, and Gemini. Prox indexes internal technical knowledge and generates visual answers such as troubleshooters, product selectors, sizing calculators, and step-by-step guides. Backed by Y Combinator (F25), Bloomberg Beta, and investors from OpenAI and Microsoft, and based in San Francisco.
image: https://useprox.com/favicon.ico
layout: provider
mcp_servers:
- description: Prox's hosted Model Context Protocol connector. Lets ChatGPT, Claude, Copilot, and Gemini query a manufacturer's Prox workspace — products, knowledge trees, and wiki nodes grounded in the company's ma
  name: Prox MCP Server
  slug: prox
modified: '2026-07-20'
name: Prox
nav: Providers
network: true
overview: 'Prox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Manufacturing, and Product Support.


  Prox''s developer surface includes documentation, authentication, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: Prox Plans Pricing
  plan_count: 0
  slug: prox-plans-pricing
random_paper: 17
scopes:
- name: Prox Scopes
  scope_count: 4
  slug: prox-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 25.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prox/prox-2026-09-02T152244.png
security:
- kind: authentication
  name: Prox Authentication
  slug: prox-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Prox Domain Security
  slug: prox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prox Trust Center
  slug: prox-trust-center
  summary_line: trust center published
slug: prox
tags:
- Company
- Artificial Intelligence
- MCP
- Manufacturing
- Product Support
- Knowledge Base
- Documentation
- Agents
website: https://useprox.com/
---

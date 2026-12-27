---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An undocumented Model Context Protocol server operated by Copper at mcp.getcopper.com. The host publishes RFC 8414 OAuth 2.0 Authorization Server Metadata at /.well-known/oauth-authorization-server de
  name: Copper MCP Server
  slug: copper-mcp-server
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/copper-banking/security/copper-banking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copper-banking-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getcopper.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getcopper.com/blog
- group: operate
  title: ''
  type: Support
  url: https://getcopper.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getcopper.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/61f9b891f832346a0a7b9f9a/65554dcca822725a736a8e84_da54d9e097d505e5874cac4bd7088ba6_Privacy%20Policy_11.20.2023.docx.pdf
- group: auth
  title: ''
  type: Compliance
  url: https://www.getcopper.com/legal/glba
- group: agent
  href: https://artifacts.apis.io/copper-banking/well-known/copper-banking-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/copper-banking-well-known.yml
- group: agent
  href: https://artifacts.apis.io/copper-banking/mcp/copper-banking-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/copper-banking-mcp.yml
- group: auth
  href: https://artifacts.apis.io/copper-banking/scopes/copper-banking-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/copper-banking-scopes.yml
- group: auth
  href: https://artifacts.apis.io/copper-banking/authentication/copper-banking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/copper-banking-authentication.yml
- group: design
  href: https://artifacts.apis.io/copper-banking/conformance/copper-banking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/copper-banking-conformance.yml
- group: design
  href: https://artifacts.apis.io/copper-banking/lifecycle/copper-banking-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/copper-banking-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/copper-banking/llms/copper-banking-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/copper-banking-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/copper-banking_stock/
- group: commercial
  href: https://artifacts.apis.io/copper-banking/terms/copper-banking-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/copper-banking-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/copper-banking/privacy/copper-banking-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/copper-banking-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/copper-banking/eligibility/copper-banking-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/copper-banking-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/copper-banking/ai-preferences/copper-banking-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/copper-banking-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/copper-banking/data-license/copper-banking-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/copper-banking-data-license.yml
created: '2026-08-04'
description: Copper (Copper Banking) is a Seattle-based consumer fintech founded in 2019 by Eddie Behringer and Stefan Berglund that began as a teen banking app and debit card built on the Synapse banking-as-a-service platform. After Synapse's collapse Copper abruptly discontinued its bank deposit accounts and debit cards in May 2024 and repositioned as a financial-empowerment and earning app, where members earn cash and gift-card rewards through cash back, surveys, receipt scanning, games and referrals, alongside financial-literacy content, guides and in-school workshops. Copper publishes no public developer portal, documentation or API specification; the only machine-readable surface reachable without credentials is an OAuth 2.0 authorization server for a Model Context Protocol endpoint at mcp.getcopper.com.
image: https://cdn.prod.website-files.com/61f9b891f832346a0a7b9f9a/673cf4a1dd4ac006b4602fab_OpenGraph_1200x627.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getcopper.com.
  name: Copper Banking MCP Server
  slug: copper
modified: '2026-08-04'
name: Copper Banking
nav: Providers
network: true
overview: 'Copper Banking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Consumer Finance, and Financial Literacy.


  Copper Banking''s developer surface includes engineering blog, support, authentication, and 17 more developer resources.'
random_paper: 24
scopes:
- name: Copper Banking Scopes
  scope_count: 2
  slug: copper-banking-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 20.4
      score: 26.5
      weight: 0.15
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.34
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/copper-banking/copper-banking-2026-08-07T163809.png
security:
- kind: authentication
  name: Copper Banking Authentication
  slug: copper-banking-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Copper Banking Domain Security
  slug: copper-banking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: copper-banking
tags:
- Company
- Financial Services
- Fintech
- Consumer Finance
- Financial Literacy
- Rewards
- Neobank
- Mobile Banking
- Teen Banking
- MCP
website: https://www.getcopper.com/
---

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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://asaak.com
- group: start
  title: ''
  type: SignUp
  url: https://app.asaak.com/
- group: company
  title: ''
  type: Blog
  url: https://www.asaak.com/newsroom/categories/blog
- group: operate
  title: ''
  type: Support
  url: https://www.asaak.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.asaak.net/v0/app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.asaak.net/v0/app/privacy/
- group: agent
  href: https://artifacts.apis.io/asaak/mcp/asaak-mcp.yml
  title: Asaak Site MCP (Wix)
  type: MCPServer
  url: mcp/asaak-mcp.yml
- group: agent
  href: https://artifacts.apis.io/asaak/llms/asaak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asaak-llms.txt
- group: auth
  href: https://artifacts.apis.io/asaak/security/asaak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asaak-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/asaak/terms/asaak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asaak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asaak/privacy/asaak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asaak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asaak/eligibility/asaak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asaak-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asaak/ai-preferences/asaak-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asaak-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/asaak/data-license/asaak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asaak-data-license.yml
created: '2026-07-17'
description: Asaak is an East African fintech company, headquartered in Kampala, Uganda, that provides asset financing and working capital to small businesses and individual entrepreneurs who are underserved by traditional banks. Its core products are loans for boda boda motorcycles, fuel, and smartphones, delivered through a mobile-first application with a simple four-step flow of apply, qualify, receive financing, and repay to build credit. Asaak operates branches across Uganda (Kampala, Jinja, Mukono, Matugga, Nabbingo, Fort Portal, Gulu, and Soroti) and is a 500 Global portfolio company. It runs a backend admin platform at api.asaak.net and a Wix-hosted marketing site that exposes a live Model Context Protocol (MCP) endpoint for agentic access to public site content. Asaak does not currently publish a public developer API or OpenAPI.
image: https://asaak-ireland-static.s3.amazonaws.com/img/logo_full.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.asaak.com over HTTP; 7 tools listed.
  name: Asaak Site MCP (Wix)
  slug: asaak-site
modified: '2026-07-18'
name: Asaak
nav: Providers
network: true
overview: 'Asaak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Asset Financing, and Financial Services.


  Asaak''s developer surface includes signup flow, engineering blog, support, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uganda
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 12.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asaak/asaak-2026-07-25T201359.png
security:
- kind: domain-security
  name: Asaak Domain Security
  slug: asaak-domain-security
  summary_line: TLSv1.3 · HSTS
slug: asaak
tags:
- Company
- Fintech
- Lending
- Asset Financing
- Financial Services
- Working Capital
- Africa
- Uganda
- Mobility
website: https://asaak.com
---

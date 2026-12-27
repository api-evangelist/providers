---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A Model Context Protocol server published on garten's own host at https://tv.garten.co/mcp, serving the garten TV wellness-video property. The endpoint is provided by the Uscreen streaming platform th
  name: garten TV MCP Server
  slug: garten-tv-mcp-server
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://garten.co/
- group: company
  title: ''
  type: About
  url: https://garten.co/about/
- group: company
  title: ''
  type: Blog
  url: https://garten.co/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://garten.co/feed/
- group: operate
  title: ''
  type: Support
  url: https://garten.co/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://solutionsdesk.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://garten.co/get-started/
- group: start
  title: ''
  type: Login
  url: https://client.garten.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://garten.co/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://garten.co/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://garten.co/careers/
- group: company
  title: ''
  type: Press
  url: https://garten.co/press/
- group: company
  title: ''
  type: Partners
  url: https://garten.co/become-partner/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getgarten
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/getgarten
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/garten_stock/
- group: agent
  href: https://artifacts.apis.io/garten/mcp/garten-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/garten-mcp.yml
- group: agent
  href: https://artifacts.apis.io/garten/well-known/garten-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/garten-well-known.yml
- group: auth
  href: https://artifacts.apis.io/garten/authentication/garten-authentication.yml
  title: ''
  type: Authentication
  url: authentication/garten-authentication.yml
- group: auth
  href: https://artifacts.apis.io/garten/scopes/garten-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/garten-scopes.yml
- group: design
  href: https://artifacts.apis.io/garten/conformance/garten-conformance.yml
  title: ''
  type: Conformance
  url: conformance/garten-conformance.yml
- group: auth
  href: https://artifacts.apis.io/garten/security/garten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/garten-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/garten/llms/garten-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/garten-llms.txt
- group: commercial
  href: https://artifacts.apis.io/garten/terms/garten-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/garten-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/garten/privacy/garten-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/garten-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/garten/eligibility/garten-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/garten-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/garten/ai-preferences/garten-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/garten-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/garten/data-license/garten-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/garten-data-license.yml
created: '2026-08-04'
description: 'garten (styled lowercase; formerly Oh My Green) is a workplace food and wellbeing company founded in 2014 by Michael Heinrich and backed by Y Combinator, headquartered in the San Francisco Bay Area. It runs turn-key office micro-kitchens and pantries (garten Kitchen), self-serve micro-markets with cashless checkout kiosks (garten Market), corporate catering and cafe management (garten Catering), and virtual and on-site wellbeing programming (garten Wellbeing, plus the garten TV streaming property), serving employers including Google, Nike, Ford and Autodesk across roughly twenty US metros. garten was acquired by the chef-driven catering platform HUNGRY in 2025. garten publishes no public developer portal, API reference, SDK or machine-readable REST contract: its client ordering surface at client.garten.co / api.garten.co is a credentialed Spree/Solidus commerce application whose API rejects anonymous calls with "You must specify an API key." The one genuinely public, machine-readable
  agent surface sits on its Uscreen-powered streaming property garten TV (tv.garten.co), which serves a Model Context Protocol server at /mcp guarded by a full OAuth 2.1 stack: RFC 9728 protected-resource metadata, RFC 8414 authorization-server metadata, PKCE S256, RFC 7591 dynamic client registration, RFC 8707 resource indicators, and seven named read/write scopes.'
image: https://garten.co/wp-content/uploads/2020/04/Garten-Logo-Navy-Tight.svg
layout: provider
mcp_servers:
- description: Remote MCP server at tv.garten.co over HTTP.
  name: Garten MCP Server
  slug: garten-tv
modified: '2026-08-04'
name: Garten
nav: Providers
network: true
overview: 'Garten is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Service, Corporate Wellness, Workplace, and Catering.


  Garten''s developer surface includes engineering blog, support, signup flow, authentication, and 24 more developer resources.'
random_paper: 1
scopes:
- name: Garten Scopes
  scope_count: 7
  slug: garten-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 70.0
    operational_transparency: 0.0
  previous_composite: 21.9
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/garten/garten-2026-08-07T165538.png
security:
- kind: authentication
  name: Garten Authentication
  slug: garten-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Garten Domain Security
  slug: garten-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: garten
tags:
- Company
- Food Service
- Corporate Wellness
- Workplace
- Catering
- Employee Benefits
- Micro Market
- Facilities Management
- Hospitality
- Streaming Video
- MCP
website: https://garten.co/
---

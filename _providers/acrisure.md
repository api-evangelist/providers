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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server operated by Acrisure at https://api.acrisure.com/v1/mcp. Production and live, protected by Microsoft Entra ID via an authorization-code + PKCE flow carrying the si
  name: Acrisure MCP Server
  slug: acrisure-mcp-server
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/acrisure/security/acrisure-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acrisure-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acrisure/security/acrisure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acrisure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.acrisure.com/
- group: company
  title: ''
  type: About
  url: https://www.acrisure.com/about-acrisure
- group: company
  title: ''
  type: Blog
  url: https://www.acrisure.com/blog
- group: company
  title: ''
  type: News
  url: https://www.acrisure.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.acrisure.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://customer.acrisure.com/portal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acrisure.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acrisure.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.acrisure.com/careers
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/acrisure_stock/
- group: agent
  href: https://artifacts.apis.io/acrisure/well-known/acrisure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acrisure-well-known.yml
- group: auth
  href: https://artifacts.apis.io/acrisure/well-known/acrisure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/acrisure-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.acrisure.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/acrisure/authentication/acrisure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acrisure-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acrisure/scopes/acrisure-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/acrisure-scopes.yml
- group: agent
  href: https://artifacts.apis.io/acrisure/mcp/acrisure-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acrisure-mcp.yml
- group: design
  href: https://artifacts.apis.io/acrisure/conformance/acrisure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acrisure-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/acrisure/terms/acrisure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acrisure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acrisure/privacy/acrisure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acrisure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acrisure/eligibility/acrisure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acrisure-eligibility.yml
coverage:
  checked: '2026-08-06'
  detail: Acrisure runs a live OAuth-protected MCP server at api.acrisure.com/v1/mcp — proven by an application-level 403 on tools/list against a control sibling path that 404s — but publishes no OpenAPI, no tool list and no documentation for it anywhere, and its llms.txt and /ai/*.json endpoints still serve the unshipped Sitecore XM Cloud demo fixture for a fictional "Skate Park" skate-brand wholesaler instead of anything about Acrisure.
  evidence:
  - status: 403
    url: https://api.acrisure.com/v1/mcp
  - status: 404
    url: https://api.acrisure.com/v1/mcpZZZ
  - status: 200
    url: https://api.acrisure.com/.well-known/oauth-authorization-server
  - status: 404
    url: https://api.acrisure.com/.well-known/oauth-protected-resource
  - status: 200
    url: https://www.acrisure.com/llms.txt
  - status: 200
    url: https://www.acrisure.com/ai/summary.json
  - status: 404
    url: https://api.acrisure.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-06'
description: Acrisure is a global fintech and insurance brokerage headquartered in Grand Rapids, Michigan, founded in 2005 and grown from $38M to roughly $5B in revenue with more than 19,000 colleagues across 500+ offices in over 20 countries. It sells commercial and personal insurance, employee benefits, payroll and HR, reinsurance, surety bonds, trade credit, mortgages, managed IT and cybersecurity through a partner-agency model rather than a developer platform. Acrisure publishes no developer portal, no API reference and no machine-readable specification of any kind, but it does operate an undocumented, OAuth-protected Model Context Protocol server at api.acrisure.com/v1/mcp behind Microsoft Entra ID — discoverable only from the `mcp_user` scope in its RFC 8414 authorization-server metadata.
image: https://edge.sitecorecloud.io/acrisurellc1-acrisure-prod-0dbe/media/Project/Acrisure/Acrisure-Site/Master-Site/Acrisure-Logo/acrisure-logo-large.png
layout: provider
mcp_servers:
- description: Acrisure operates a hosted, production Model Context Protocol server at https://api.acrisure.com/v1/mcp, protected by Microsoft Entra ID. It is not announced in any Acrisure documentation, press relea
  name: Acrisure MCP Server
  slug: acrisure
modified: '2026-08-06'
name: Acrisure
nav: Providers
network: true
overview: 'Acrisure is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurance Brokerage, Fintech, Employee Benefits, and Payroll HR.


  Acrisure''s developer surface includes engineering blog, product news, support, signup flow, authentication, and 17 more developer resources.'
random_paper: 22
scopes:
- name: Acrisure Scopes
  scope_count: 2
  slug: acrisure-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 16.6
      score: 37.2
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 37.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acrisure/acrisure-2026-08-07T160845.png
security:
- kind: authentication
  name: Acrisure Authentication
  slug: acrisure-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Acrisure Domain Security
  slug: acrisure-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Acrisure Vulnerability Disclosure
  slug: acrisure-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: acrisure
tags:
- Insurance
- Insurance Brokerage
- Fintech
- Employee Benefits
- Payroll HR
- Reinsurance
- Risk Management
- Cybersecurity
- Mortgage
- Surety
- MCP
- OAuth
- Authentication
website: https://www.acrisure.com/
---

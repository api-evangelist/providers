---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: listed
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ambrook provides a financial management API for farms and related businesses, documented on their pricing and developer pages.
  name: Ambrook API
  slug: ambrook-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/ambrook/plans/ambrook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ambrook-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ambrook/hosts/ambrook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ambrook-hosts.yml
- group: build
  href: https://artifacts.apis.io/ambrook/integrations/ambrook-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ambrook-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://ambrook.com/offrange/tag/security
- group: company
  title: ''
  type: Newsroom
  url: https://ambrook.com/press
- group: other
  title: ''
  type: Leadership
  url: https://ambrook.com/offrange/tag/team
- group: start
  title: ''
  type: GettingStarted
  url: https://support.ambrook.com/en/articles/12747019-how-to-setup-inventory
- group: company
  title: ''
  type: BlogRSS
  url: https://ambrook.com/rss-inside-ambrook.xml
- group: company
  title: ''
  type: Website
  url: https://ambrook.com
- group: commercial
  title: ''
  type: Pricing
  url: https://ambrook.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ambrook.com/overview/get-started
- group: start
  title: ''
  type: Login
  url: https://ambrook.com/login
- group: company
  title: ''
  type: Blog
  url: https://ambrook.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.ambrook.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ambrook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ambrook.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ambrook
- group: agent
  href: https://artifacts.apis.io/ambrook/mcp/ambrook-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ambrook-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ambrook/authentication/ambrook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ambrook-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ambrook/scopes/ambrook-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ambrook-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ambrook/well-known/ambrook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ambrook-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ambrook/llms/ambrook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ambrook-llms.txt
- group: auth
  href: https://artifacts.apis.io/ambrook/security/ambrook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambrook-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ambrook/terms/ambrook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ambrook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ambrook/privacy/ambrook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ambrook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ambrook/eligibility/ambrook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ambrook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ambrook/ai-preferences/ambrook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ambrook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ambrook/data-license/ambrook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ambrook-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ambrook/ambrook-plugin
coverage:
  checked: '2026-12-07'
  detail: MCP endpoint https://api.ambrook.com/mcp returns 401 Unauthorized, requiring authentication.
  evidence:
  - status: 401
    url: https://api.ambrook.com/mcp
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Ambrook is financial management software for farms, ranches, and the trades — construction, trucking, manufacturing, and the interconnected businesses that produce, build, and move physical goods. Founded in 2020 and based in New York, it combines bookkeeping, invoicing, payments, and inventory in one platform, with Schedule F/C tax alignment, enterprise tagging for tracking profitability by business line, and cost-per-head livestock tracking. Positioned as a QuickBooks alternative for agriculture and margin-sensitive industries, Ambrook pairs a full-featured mobile app with U.S.-based, ag-centric support. It also operates an OAuth-gated Model Context Protocol (MCP) server that lets AI agents connect to a business's Ambrook data via a read-only GraphQL surface. Ambrook raised a $26.1M Series A and is backed by investors including Homebrew.
image: https://ambrook.com/img/share/default-og.png
layout: provider
mcp_servers:
- description: Ambrook operates a hosted Model Context Protocol (MCP) server that lets AI agents connect to a farm/trade business's Ambrook accounting data. Access is gated by an OAuth 2.1 authorization-code flow (P
  name: Ambrook MCP Server
  slug: ambrook
modified: '2026-10-06'
name: Ambrook
nav: Providers
network: true
overview: 'Ambrook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Agriculture, Accounting, and Bookkeeping.


  Ambrook''s developer surface includes getting-started guide, pricing, signup flow, engineering blog, support, authentication, and 23 more developer resources.'
plans:
- name: Ambrook Plans Pricing
  plan_count: 1
  slug: ambrook-plans-pricing
random_paper: 27
scopes:
- name: Ambrook Scopes
  scope_count: 5
  slug: ambrook-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    base: 29.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 70.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ambrook/ambrook-2026-07-25T200036.png
security:
- kind: authentication
  name: Ambrook Authentication
  slug: ambrook-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ambrook Domain Security
  slug: ambrook-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ambrook
tags:
- Company
- Fintech
- Agriculture
- Accounting
- Bookkeeping
- Payments
- Farm Management
- MCP
website: https://ambrook.com
---

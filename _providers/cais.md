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
    error_semantics: documented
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
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CAIS operates a remote Model Context Protocol server at https://mcp.caisgroup.com/mcp, announced 2026-05-19 as the first surface of the company's "Alts Engine" strategy and initially available to a se
  name: CAIS MCP Server
  slug: cais-mcp-server
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/cais/security/cais-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cais-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cais/mcp/cais-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cais-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cais/well-known/cais-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cais-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cais/authentication/cais-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cais-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cais/scopes/cais-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cais-scopes.yml
- group: design
  href: https://artifacts.apis.io/cais/conformance/cais-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cais-conformance.yml
- group: design
  href: https://artifacts.apis.io/cais/conventions/cais-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cais-conventions.yml
- group: design
  href: https://artifacts.apis.io/cais/errors/cais-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cais-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/cais/llms/cais-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cais-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.caisgroup.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cais_stock/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.caisgroup.com/financial-advisor/how-we-partner/integrations
- group: docs
  title: ''
  type: Documentation
  url: https://www.caisgroup.com/financial-advisor/cais-platform/cais-solutions
- group: operate
  title: ''
  type: Support
  url: https://www.caisgroup.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.caisgroup.com/insights
- group: start
  title: ''
  type: SignUp
  url: https://www.caisgroup.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://members.caisgroup.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caisgroup.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caisgroup.com/legal/privacy-policy
- group: other
  title: ''
  type: Accessibility
  url: https://www.caisgroup.com/legal/accessibility-commitment
- group: other
  title: ''
  type: BusinessContinuity
  url: https://www.caisgroup.com/legal/business-continuity-plan
- group: company
  title: ''
  type: Press
  url: https://www.caisgroup.com/our-company/press
- group: other
  title: ''
  type: Podcast
  url: https://www.caisgroup.com/podcast
- group: other
  title: ''
  type: CaseStudies
  url: https://www.caisgroup.com/case-studies
- group: company
  title: ''
  type: Careers
  url: https://www.caisgroup.com/our-company/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cais
- group: build
  title: ''
  type: Integrations
  url: https://www.caisgroup.com/financial-advisor/how-we-partner/integrations
- group: commercial
  href: https://artifacts.apis.io/cais/terms/cais-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cais-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cais/privacy/cais-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cais-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cais/eligibility/cais-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cais-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cais/data-license/cais-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cais-data-license.yml
created: '2026-08-01'
description: CAIS (Capital Integration Systems LLC) is a New York-headquartered fintech company operating the leading alternative investment platform for independent wealth management. Founded in 2009 by Matt Brown, CAIS connects financial advisors with a curated menu of private equity, private credit, hedge fund, real estate, infrastructure, structured note and precious metals strategies from third-party asset managers and bank issuers, and pairs the marketplace with CAIS Solutions (a SaaS trade and post-trade operating layer for RIAs, aggregators and independent broker-dealers), CAIS IQ (advisor education), Compass (portfolio construction) and CAISey (an AI assistant). The platform serves 2,500+ wealth management firms and 65,000+ advisors overseeing roughly $8.5 trillion in end-client assets, with technology integrations into major custodians (Fidelity, BNY Pershing, Schwab Advisor Services, Goldman Sachs Custody Solutions), reporting providers (Addepar, Black Diamond, Envestnet, Orion,
  Tamarac) and 30+ fund administrators, plus DTCC AIP reporting. In May 2026 CAIS launched a remote Model Context Protocol (MCP) server as part of its "Alts Engine" strategy, exposing fund, holdings, education and identity data to AI agents over OAuth 2.1.
image: https://www.caisgroup.com/favicon.ico
layout: provider
mcp_servers:
- description: 'CAIS runs an official remote MCP server at https://mcp.caisgroup.com/mcp, announced 2026-05-19 alongside an integration with Anthropic''s Claude. Per the announcement, "By launching as a Model Context '
  name: CAIS MCP Server
  slug: cais
modified: '2026-08-01'
name: CAIS
nav: Providers
network: true
overview: 'CAIS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Alternative Investments, Wealth Management, Financial Services, and Fintech.


  CAIS''s developer surface includes authentication, documentation, support, engineering blog, signup flow, and 26 more developer resources.'
random_paper: 16
scopes:
- name: CAIS Scopes
  scope_count: 12
  slug: cais-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 25.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cais/cais-2026-08-07T162901.png
security:
- kind: authentication
  name: CAIS Authentication
  slug: cais-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: CAIS Domain Security
  slug: cais-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cais
tags:
- Company
- Alternative Investments
- Wealth Management
- Financial Services
- Fintech
- Private Markets
- Asset Management
- Structured Products
- Investment Platform
- Artificial Intelligence
website: https://www.caisgroup.com/
---

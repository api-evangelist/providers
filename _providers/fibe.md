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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 28.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OAuth-protected Model Context Protocol (JSON-RPC 2.0) server exposing Fibe''s consumer lending platform to AI agents. Advertised scopes: loan.read (read loan/eligibility information) and loan.apply (su'
  name: Fibe MCP Server
  slug: fibe-mcp-server
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/fibe/mcp/fibe-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fibe-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fibe/authentication/fibe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fibe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fibe/scopes/fibe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fibe-scopes.yml
- group: agent
  href: https://artifacts.apis.io/fibe/well-known/fibe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fibe-well-known.yml
- group: design
  href: https://artifacts.apis.io/fibe/conformance/fibe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fibe-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.fibe.in/about-us/
- group: agent
  href: https://artifacts.apis.io/fibe/llms/fibe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fibe-llms.txt
- group: auth
  href: https://artifacts.apis.io/fibe/security/fibe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fibe-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fibe.in/mcp/
- group: company
  title: ''
  type: Blog
  url: https://www.fibe.in/blogs/
- group: operate
  title: ''
  type: Support
  url: https://www.fibe.in/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://portal.fibe.in/SignUp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fibe.in/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fibe.in/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://fibe.in
- group: commercial
  href: https://artifacts.apis.io/fibe/terms/fibe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fibe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fibe/privacy/fibe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fibe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fibe/compliance/fibe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fibe-compliance.yml
- group: other
  href: https://artifacts.apis.io/fibe/eligibility/fibe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fibe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fibe/data-license/fibe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fibe-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fibe.in/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Fibe (formerly EarlySalary) is a digital consumer lending platform in India, founded in 2015 and headquartered in Pune. It offers instant personal loans up to Rs 10 lakh, loans against mutual funds, fixed deposits, a co-branded Fibe Axis Bank credit card, insurance, and purpose-driven (BNPL) financing across education, healthcare, travel, e-commerce, and solar. As of March 2026 Fibe reports over Rs 48,000 crore disbursed across 9.8 million loans to 3.3 million customers and 46 million app downloads. Fibe is ISO/IEC 27001, SOC 2, and PCI DSS certified. Notably, Fibe operates a live, OAuth-protected Model Context Protocol (MCP) server that lets AI agents read loan/eligibility information and initiate loan applications (scopes loan.read and loan.apply). Fibe publishes no public REST/OpenAPI developer surface; its machine-facing surface is the MCP server, secured with OAuth 2.0 authorization-code + PKCE and dynamic client registration.
image: https://www.fibe.in/Fibe-og-img.png
layout: provider
modified: '2026-07-19'
name: Fibe
nav: Providers
network: true
overview: 'Fibe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Personal Loans, and Consumer Finance.


  Fibe''s developer surface includes authentication, engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 6
scopes:
- name: Fibe Scopes
  scope_count: 2
  slug: fibe-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 26.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.7
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 29.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fibe/fibe-2026-07-25T214400.png
security:
- kind: authentication
  name: Fibe Authentication
  slug: fibe-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Fibe Domain Security
  slug: fibe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fibe
tags:
- Company
- Fintech
- Lending
- Personal Loans
- Consumer Finance
- India
- Credit
- MCP
- Agents
website: https://fibe.in
---

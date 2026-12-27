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
    error_semantics: derived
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Live Model Context Protocol server operated by ServiceUp at api.serviceup.com/mcp, exposing the agentic repair platform to MCP clients. The endpoint is protected by OAuth 2.1 (authorization code + PKC
  name: ServiceUp MCP Server
  slug: serviceup-mcp-server
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/serviceup/security/serviceup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/serviceup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/serviceup/security/serviceup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serviceup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.serviceup.com/
- group: start
  title: ''
  type: Login
  url: https://app.serviceup.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.serviceup.com/company/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.serviceup.com/company/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.serviceup.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.serviceup.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ServiceUpAuto
- group: auth
  title: ''
  type: Compliance
  url: https://trust.serviceup.com/
- group: agent
  href: https://artifacts.apis.io/serviceup/well-known/serviceup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serviceup-well-known.yml
- group: agent
  href: https://artifacts.apis.io/serviceup/mcp/serviceup-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/serviceup-mcp.yml
- group: auth
  href: https://artifacts.apis.io/serviceup/scopes/serviceup-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/serviceup-scopes.yml
- group: auth
  href: https://artifacts.apis.io/serviceup/authentication/serviceup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serviceup-authentication.yml
- group: build
  href: https://artifacts.apis.io/serviceup/packages/serviceup-packages.yml
  title: ''
  type: Packages
  url: packages/serviceup-packages.yml
- group: design
  href: https://artifacts.apis.io/serviceup/conformance/serviceup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serviceup-conformance.yml
- group: design
  href: https://artifacts.apis.io/serviceup/conventions/serviceup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serviceup-conventions.yml
- group: design
  href: https://artifacts.apis.io/serviceup/errors/serviceup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/serviceup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/serviceup/lifecycle/serviceup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/serviceup-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/serviceup/llms/serviceup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serviceup-llms.txt
- group: commercial
  href: https://artifacts.apis.io/serviceup/terms/serviceup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/serviceup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/serviceup/privacy/serviceup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/serviceup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/serviceup/eligibility/serviceup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/serviceup-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/serviceup/data-license/serviceup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/serviceup-data-license.yml
created: '2026-08-05'
description: ServiceUp is an agentic vehicle repair and maintenance platform for commercial fleets, insurance carriers and repair shops, founded in 2021 and headquartered in Los Gatos, California. The platform centralizes the full repair lifecycle — intake, shop routing, estimate and invoice approval, repair status tracking and payment — across collision, mechanical and preventative maintenance work, and layers AI Repair Agents over it that run in manual, co-pilot or autopilot control modes. ServiceUp integrates with existing fleet management systems, telematics providers and rental management systems, and operates a live, OAuth-2.1-protected Model Context Protocol (MCP) server at api.serviceup.com/mcp for agent access. The company raised a $55M Series B and ranked 77th on the 2025 Inc. 5000 list.
image: https://cdn.prod.website-files.com/65dfc331994523c04b3fbb30/6a3c44c69acc55aa24cf9bb7_7125858b1dfb99cd458a33c165bd452b_logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.serviceup.com over HTTP.
  name: ServiceUp MCP Server
  slug: serviceup
modified: '2026-08-05'
name: ServiceUp
nav: Providers
network: true
overview: 'ServiceUp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Management, Vehicle Repair, Automotive, and Insurance.


  ServiceUp''s developer surface includes engineering blog, support, authentication, and 21 more developer resources.'
random_paper: 22
scopes:
- name: ServiceUp Scopes
  scope_count: 3
  slug: serviceup-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.2
      facet: regulatory
      mean: 16.6
      score: 31.3
      weight: 0.15
    base: 24.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.2
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/serviceup/serviceup-2026-09-02T155016.png
security:
- kind: authentication
  name: ServiceUp Authentication
  slug: serviceup-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ServiceUp Domain Security
  slug: serviceup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ServiceUp Trust Center
  slug: serviceup-trust-center
  summary_line: SOC 2, ISO 27001
slug: serviceup
tags:
- Company
- Fleet Management
- Vehicle Repair
- Automotive
- Insurance
- Maintenance
- AI Agents
- MCP
- Transportation
website: https://www.serviceup.com/
---

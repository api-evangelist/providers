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
    agent_skills: documented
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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cytora's production REST API for digital risk processing — the "preferred method" of submission intake described in its own Risk Flow Academy. The gateway is real (api.cytora.com resolves via gateway.
  name: Cytora Platform API
  slug: cytora-platform-api
- description: The OAuth 2.0 / OpenID Connect authorization server that fronts every Cytora integration, running on an Auth0 EU tenant (cytora-prod.eu.auth0.com). This is the only Cytora surface that answers anonymo
  name: Cytora Identity (Auth0 OIDC)
  slug: cytora-identity-auth0-oidc
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/cytora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/cytora/lifecycle/cytora-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cytora-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cytora/mcp/cytora-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cytora-mcp.yml
- group: other
  href: https://artifacts.apis.io/cytora/hosts/cytora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cytora-hosts.yml
- group: build
  href: https://artifacts.apis.io/cytora/integrations/cytora-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cytora-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cytora/vendors/cytora-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cytora-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cytora.com/digital-risk-processing/pricing-integration
- group: auth
  href: https://artifacts.apis.io/cytora/security/cytora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cytora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cytora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cytora.com/
- group: company
  title: ''
  type: Blog
  url: https://cytora.com/risk-flow-center/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cytora.com/
- group: design
  href: https://artifacts.apis.io/cytora/lifecycle/cytora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cytora-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cytora.com/
- group: auth
  href: https://artifacts.apis.io/cytora/security/cytora-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cytora-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cytora.com/
- group: design
  href: https://artifacts.apis.io/cytora/conformance/cytora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cytora-conformance.yml
- group: auth
  title: ''
  type: Authentication
  url: https://auth.cytora.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/cytora/authentication/cytora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cytora-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cytora/scopes/cytora-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cytora-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cytora/well-known/cytora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cytora-well-known.yml
- group: design
  href: https://artifacts.apis.io/cytora/conventions/cytora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cytora-conventions.yml
- group: agent
  href: https://artifacts.apis.io/cytora/llms/cytora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cytora-llms.txt
- group: start
  title: ''
  type: Login
  url: https://uwp.cytora.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cytora
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cytora
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cytora.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://cytora.com/cookie-policy
- group: operate
  title: ''
  type: Support
  url: https://cytora.com/about-us/contact-us
- group: other
  title: ''
  type: Customers
  url: https://cytora.com/customers
- group: company
  title: ''
  type: Partners
  url: https://cytora.com/digital-risk-processing/data-ecosystem
- group: other
  href: https://artifacts.apis.io/cytora/privacy/cytora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cytora-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cytora/compliance/cytora-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cytora-compliance.yml
coverage:
  checked: '2026-12-08'
  detail: Documentation and API gateway require authentication; no public OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://docs.cytora.com/
  reason: auth-required
  state: gated
created: '2026-07-25'
description: 'Cytora is a London-headquartered insurtech, founded in 2012 as a University of Cambridge spinout, that sells a digital risk processing platform to commercial insurers, wholesale brokers, MGAs and reinsurers. Its software ingests inbound submissions arriving as email, PDF, spreadsheet and broker API payloads, digitises them against pre-built line-of-business schemas (property, commercial combined, construction, cyber, fleet, general liability, professional liability, D&O, E&O, management liability), augments them from a data ecosystem of roughly sixty third-party risk-data partners, evaluates them against appetite and priority rules, and routes them into downstream underwriting and claims systems. Use cases span new business, renewals, mid-term adjustments, claims FNOL and post-FNOL intake, and facultative and treaty reinsurance submissions. Named customers include Zurich, Chubb, Markel, Beazley, Travelers, Tokio Marine, Ecclesiastical, Arch, Everest and TransRe. Applied Systems
  acquired Cytora in September 2025. Its API posture is partner-gated and enterprise-only: Cytora runs a real production API gateway at api.cytora.com and a real ReadMe-hosted API reference at docs.cytora.com, but the documentation site is entirely password-protected (HTTP 302 to a password wall, robots.txt Disallow) and the gateway resets anonymous TLS connections. There is no self-serve developer signup, no public OpenAPI, no public Postman collection and no published webhook or event catalog. The only externally verifiable technical surface is the Auth0 OIDC discovery document at auth.cytora.com, which confirms OAuth 2.0 client-credentials and authorization-code flows for provisioned partner integrations. The United Kingdom home market has no open-insurance mandate, so nothing compels Cytora to expose any of this publicly.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cytora.com over HTTP.
  name: Cytora MCP Server
  slug: cytora
modified: '2026-07-25'
name: Cytora
nav: Providers
network: true
overview: 'Cytora is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Insurtech, Commercial Insurance, and Underwriting.


  Cytora''s developer surface includes pricing, documentation, engineering blog, authentication, support, and 28 more developer resources.'
random_paper: 18
scopes:
- name: Cytora Scopes
  scope_count: 14
  slug: cytora-scopes
  summary_line: 14 scopes · clientCredentials/authorizationCode
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 16.6
      score: 21.8
      weight: 0.15
    base: 24.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 25.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cytora/cytora-2026-07-25T211113.png
security:
- kind: authentication
  name: Cytora Authentication
  slug: cytora-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Cytora Domain Security
  slug: cytora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cytora Trust Center
  slug: cytora-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27001:2013, ISO/IEC 42001:2023
slug: cytora
tags:
- Insurance
- United Kingdom
- Insurtech
- Commercial Insurance
- Underwriting
- Claims
- Risk Data
- Property and Casualty
- Reinsurance
- Brokerage
- Submission Intake
- Document AI
website: https://cytora.com/
---

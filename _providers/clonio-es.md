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
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP connector (streamable HTTP) that lets Claude, ChatGPT, Cursor and VS Code work with a Clonio account - read metrics, generate LinkedIn posts in the user's voice, attach images, schedule and
  name: Clonio MCP Server
  slug: clonio-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/clonio-es/plans/clonio-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clonio-es-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clonio-es/conventions/clonio-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clonio-es-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clonio-es/authentication/clonio-es-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clonio-es-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clonio-es/scopes/clonio-es-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clonio-es-scopes.yml
- group: design
  href: https://artifacts.apis.io/clonio-es/conformance/clonio-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clonio-es-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clonio-es/llms/clonio-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clonio-es-llms.txt
- group: agent
  href: https://artifacts.apis.io/clonio-es/mcp/clonio-es-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clonio-es-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clonio-es/well-known/clonio-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clonio-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/clonio-es/hosts/clonio-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clonio-es-hosts.yml
- group: build
  href: https://artifacts.apis.io/clonio-es/integrations/clonio-es-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clonio-es-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clonio-es/vendors/clonio-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clonio-es-vendors.yml
- group: build
  href: https://artifacts.apis.io/clonio-es/packages/clonio-es-packages.yml
  title: ''
  type: SDKs
  url: packages/clonio-es-packages.yml
- group: build
  href: https://artifacts.apis.io/clonio-es/packages/clonio-es-packages.yml
  title: ''
  type: Packages
  url: packages/clonio-es-packages.yml
- group: auth
  href: https://artifacts.apis.io/clonio-es/security/clonio-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clonio-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clonio.es/
- group: company
  title: ''
  type: Blog
  url: https://clonio.es/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://clonio.es/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://clonio.es/register
- group: start
  title: ''
  type: Login
  url: https://clonio.es/login
- group: operate
  title: ''
  type: Support
  url: https://clonio.es/contacto
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clonio.es/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clonio.es/privacidad
- group: commercial
  href: https://artifacts.apis.io/clonio-es/terms/clonio-es-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clonio-es-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clonio-es/privacy/clonio-es-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clonio-es-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clonio-es/eligibility/clonio-es-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clonio-es-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clonio-es/ai-preferences/clonio-es-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clonio-es-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clonio-es/data-license/clonio-es-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clonio-es-data-license.yml
created: '2026-11-04'
description: Clonio (clonio.es) is a Spanish AI writing platform for LinkedIn, operated by GRUPO TINFORCE S.L.U. (Lugo, Spain). It learns a user's own writing style to generate LinkedIn posts that read as human, built around Martín Arosa's VNC (Viralidad, Nutrición, Conversión) method, and adds viral templates, post scheduling, analytics, a Chrome extension and an MCP connector that lets AI assistants act on the platform, plus free LinkedIn formatting tools.
image: https://clonio.es/opengraph-image.jpg
layout: provider
mcp_servers:
- description: Official remote MCP connector (streamable HTTP) from Clonio (GRUPO TINFORCE S.L.U.) that lets Claude, ChatGPT, Cursor and VS Code read account metrics, posts, templates and style, generate LinkedIn po
  name: Clonio MCP Server
  slug: clonio-mcp-server
modified: '2026-11-04'
name: Clonio
nav: Providers
network: true
overview: 'Clonio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LinkedIn, Content Generation, and Social Media.


  Clonio''s developer surface includes authentication, engineering blog, pricing, signup flow, support, and 22 more developer resources.'
plans:
- name: Clonio Plans Pricing
  plan_count: 2
  slug: clonio-es-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Clonio Rate Limits
  slug: clonio-es-rate-limits
scopes:
- name: Clonio Scopes
  scope_count: 7
  slug: clonio-es-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 29.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.37
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
security:
- kind: authentication
  name: Clonio Authentication
  slug: clonio-es-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clonio Domain Security
  slug: clonio-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clonio-es
tags:
- Company
- Artificial Intelligence
- LinkedIn
- Content Generation
- Social Media
- Marketing
- Scheduling
- MCP
website: https://clonio.es/
---

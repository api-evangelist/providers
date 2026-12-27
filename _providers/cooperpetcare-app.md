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
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cooper's REST API at https://api.cooperpetcare.app, documented in the provider's llms-full.txt as a filtered public subset of its full (unpublished) OpenAPI. It covers the public catalog (service type
  name: Cooper REST API
  slug: cooper-rest-api
- description: Public remote MCP server (streamable HTTP), listed in the official MCP registry as app.cooperpetcare.www/cooper, exposing catalog, coverage, nearby caregivers, breeds, shifts and lead tools without au
  name: Cooper MCP Server
  slug: cooper-mcp-server
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/cooperpetcare-app/conventions/cooperpetcare-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cooperpetcare-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cooperpetcare-app/authentication/cooperpetcare-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cooperpetcare-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cooperpetcare-app/scopes/cooperpetcare-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cooperpetcare-app-scopes.yml
- group: design
  href: https://artifacts.apis.io/cooperpetcare-app/errors/cooperpetcare-app-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cooperpetcare-app-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/cooperpetcare-app/llms/cooperpetcare-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cooperpetcare-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/cooperpetcare-app/mcp/cooperpetcare-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cooperpetcare-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cooperpetcare-app/well-known/cooperpetcare-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cooperpetcare-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/cooperpetcare-app/hosts/cooperpetcare-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cooperpetcare-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/cooperpetcare-app/integrations/cooperpetcare-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cooperpetcare-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cooperpetcare-app/vendors/cooperpetcare-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cooperpetcare-app-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.google.com/
- group: auth
  href: https://artifacts.apis.io/cooperpetcare-app/security/cooperpetcare-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cooperpetcare-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cooperpetcare.app/
- group: company
  title: ''
  type: About
  url: https://www.cooperpetcare.app/sobre-cooper
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cooperpetcare.app/precios
- group: operate
  title: ''
  type: Support
  url: https://www.cooperpetcare.app/soporte
- group: company
  title: ''
  type: Blog
  url: https://www.cooperpetcare.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cooperpetcare.app/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cooperpetcare.app/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cooper-petcare/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cooper.petcare/
- group: other
  title: ''
  type: X
  url: https://x.com/cooper_petcare
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/app/cooper/id6760924523
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.cooper.petcare.app
- group: commercial
  href: https://artifacts.apis.io/cooperpetcare-app/terms/cooperpetcare-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cooperpetcare-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cooperpetcare-app/privacy/cooperpetcare-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cooperpetcare-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cooperpetcare-app/eligibility/cooperpetcare-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cooperpetcare-app-eligibility.yml
created: '2026-11-04'
description: Cooper (Cooper Petcare, Inc., a Delaware, USA corporation) operates a dog-care marketplace app, primarily serving Argentina with regional sites for Brazil, Chile, Mexico and Uruguay. Owners create a dog profile and request dog walking (paseos), dog boarding/daycare (guardería) or in-home training (entrenamiento); nearby vetted caregivers ("Coopers") confirm and the owner picks one, with real-time walk tracking, mandatory caregiver training, veterinary coverage and 24/7 support. Apps are published on the App Store and Google Play, and the company was surfaced through the MCP registry, with an MCP endpoint served from its website.
image: https://www.cooperpetcare.app/og-image.png
layout: provider
mcp_servers:
- description: Official public remote MCP server run by Cooper Petcare, Inc. (streamable HTTP, server name "cooper", version 0.6.0), documented in the provider's llms-full.txt and listed in the official MCP registry
  name: Cooper MCP Server
  slug: cooper-mcp-server
modified: '2026-11-04'
name: Cooper Pet Care
nav: Providers
network: true
overview: 'Cooper Pet Care is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Care, Dog Walking, Dog Boarding, and Dog Training.


  Cooper Pet Care''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 22 more developer resources.'
plans:
- name: Cooper Pet Care Plans Pricing
  plan_count: 0
  slug: cooperpetcare-app-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Cooper Pet Care Rate Limits
  slug: cooperpetcare-app-rate-limits
scopes:
- name: Cooper Pet Care Scopes
  scope_count: 2
  slug: cooperpetcare-app-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 20.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.72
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cooper Pet Care Authentication
  slug: cooperpetcare-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Cooper Pet Care Domain Security
  slug: cooperpetcare-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cooperpetcare-app
tags:
- Company
- Pet Care
- Dog Walking
- Dog Boarding
- Dog Training
- Marketplace
- Mobile App
- Argentina
- Latin America
- MCP
website: https://www.cooperpetcare.app/
---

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
    mcp_server: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JOOR's production identity service, a Keycloak realm exposing standard OpenID Connect / OAuth 2.0 endpoints (authorize, token, userinfo, introspection, JWKS) used to authenticate access to the JOOR pl
  name: JOOR Identity (OpenID Connect)
  slug: joor-identity-openid-connect
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/joor/security/joor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jooraccess.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joor
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joor.com
- group: agent
  href: https://artifacts.apis.io/joor/well-known/joor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joor-well-known.yml
- group: auth
  href: https://artifacts.apis.io/joor/authentication/joor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/joor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/joor/scopes/joor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/joor-scopes.yml
- group: design
  href: https://artifacts.apis.io/joor/conformance/joor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joor-conformance.yml
- group: design
  href: https://artifacts.apis.io/joor/lifecycle/joor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/joor-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/joor/llms/joor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joor-llms.txt
created: '2026-07-17'
description: JOOR is a New York-based SaaS company (founded 2010) operating a leading B2B wholesale fashion commerce platform and digital marketplace that connects fashion brands with retailers to run their wholesale business end to end. The platform digitizes wholesale buying with online linesheets, lookbooks, virtual showrooms, order management, and the JOOR Marketplace, alongside products such as JOOR Pay (wholesale payments), JOOR Passport (virtual trade shows), and Retail data/analytics. JOOR connects thousands of brands with hundreds of thousands of retail doors globally. Its production platform is fronted by a Kong API gateway and secured with Keycloak-based OpenID Connect authentication; API access is partner/integration-oriented rather than a self-serve public developer program. This profile was enriched from JOOR's live public surface (OIDC discovery, GitHub organization, and status page).
image: https://www.jooraccess.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Joor
nav: Providers
network: true
overview: 'Joor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Wholesale, Retail, and E-Commerce.


  Joor''s developer surface includes authentication and 9 more developer resources.'
random_paper: 2
scopes:
- name: Joor Scopes
  scope_count: 9
  slug: joor-scopes
  summary_line: 9 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 19.5
      score: 20.8
      weight: 0.15
    base: 14.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joor/joor-2026-07-25T223239.png
security:
- kind: authentication
  name: Joor Authentication
  slug: joor-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Joor Domain Security
  slug: joor-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: joor
tags:
- Company
- Fashion
- Wholesale
- Retail
- E-Commerce
- B2B
- Marketplace
- Payments
website: https://www.jooraccess.com
---

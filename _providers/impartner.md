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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST and SOAP object API (v1) for reading and writing Impartner platform records (accounts, partners, deals, and tenant-defined custom objects) using the THQL query language with skip/take paging, fie
  name: Impartner Objects API
  slug: impartner-objects-api
artifact_total: 5
asyncapis:
- description: ''
  name: Impartner Webhooks
  slug: impartner-webhooks
common:
- group: other
  href: https://artifacts.apis.io/impartner/hosts/impartner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/impartner-hosts.yml
- group: build
  href: https://artifacts.apis.io/impartner/integrations/impartner-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/impartner-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/impartner/vendors/impartner-vendors.yml
  title: ''
  type: Vendors
  url: vendors/impartner-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://impartner.com/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://impartner.com/journey-builder/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/impartner
- group: company
  title: ''
  type: Website
  url: https://impartner.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.impartner.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.impartner.com
- group: docs
  title: ''
  type: APIReference
  url: https://prod.impartner.live/swagger/ui/index
- group: start
  title: ''
  type: Login
  url: https://login.impartner.com
- group: commercial
  title: ''
  type: Pricing
  url: https://impartner.com/request-prm-pricing/
- group: company
  title: ''
  type: Blog
  url: https://impartner.com/blog
- group: operate
  title: ''
  type: Support
  url: https://impartner.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://impartner.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.impartner.com
- group: build
  title: ''
  type: Integrations
  url: https://impartner.com/integrations/
- group: auth
  href: https://artifacts.apis.io/impartner/authentication/impartner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/impartner-authentication.yml
- group: auth
  href: https://artifacts.apis.io/impartner/scopes/impartner-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/impartner-scopes.yml
- group: design
  href: https://artifacts.apis.io/impartner/conventions/impartner-conventions.yml
  title: ''
  type: Conventions
  url: conventions/impartner-conventions.yml
- group: build
  href: https://artifacts.apis.io/impartner/packages/impartner-packages.yml
  title: ''
  type: Packages
  url: packages/impartner-packages.yml
- group: build
  href: https://artifacts.apis.io/impartner/packages/impartner-packages.yml
  title: ''
  type: SDKs
  url: packages/impartner-packages.yml
- group: design
  href: https://artifacts.apis.io/impartner/lifecycle/impartner-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/impartner-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/impartner/conformance/impartner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/impartner-conformance.yml
- group: agent
  href: https://artifacts.apis.io/impartner/mcp/impartner-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/impartner-mcp.yml
- group: design
  href: https://artifacts.apis.io/impartner/asyncapi/impartner-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/impartner-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/impartner/well-known/impartner-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/impartner-well-known.yml
- group: auth
  href: https://artifacts.apis.io/impartner/security/impartner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impartner-domain-security.yml
- group: other
  href: https://artifacts.apis.io/impartner/privacy/impartner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/impartner-privacy-policy.yml
coverage:
  checked: '2026-12-12'
  detail: API spec endpoints redirect to login, indicating authentication is required to access contracts.
  evidence:
  - status: 302
    url: https://prod.impartner.live/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Impartner is a SaaS-based Partner Relationship Management (PRM) and partner revenue orchestration platform, founded in 1997 and headquartered in South Jordan, Utah, and backed by Emergence Capital. It helps enterprises manage the full indirect-channel lifecycle - partner recruitment, onboarding, deal registration, co-selling, through-channel marketing automation (TCMA), and performance measurement - from a single connected system. For developers and integrators, Impartner exposes an Objects API (version 1) over both REST and SOAP, queried with THQL (The Impartner Query Language), secured by an Auth0-based OAuth2 / OpenID Connect identity layer plus per-tenant API keys, and extended through workflow-engine webhooks and a family of first-party @impartner npm packages, design system, and CLI for building applications on Impartner Orchestration Studio.
image: https://impartner.com/wp-content/uploads/2023/01/impartner-logo.png
layout: provider
modified: '2026-07-19'
name: Impartner
nav: Providers
network: true
overview: 'Impartner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Partner Relationship Management, PRM, and Channel Management.


  The Impartner catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Impartner''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, support, authentication, and 22 more developer resources.'
random_paper: 18
scopes:
- name: Impartner Scopes
  scope_count: 14
  slug: impartner-scopes
  summary_line: 14 scopes
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 40.7
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/impartner/impartner-2026-08-17T123914.png
security:
- kind: authentication
  name: Impartner Authentication
  slug: impartner-authentication
  summary_line: oauth2/openIdConnect/apiKey · 3 schemes
- kind: domain-security
  name: Impartner Domain Security
  slug: impartner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: impartner
tags:
- Company
- Software-as-a-Service
- Partner Relationship Management
- PRM
- Channel Management
- Partner Ecosystem
- Through-Channel Marketing
- Sales
- CRM
website: https://impartner.com
---

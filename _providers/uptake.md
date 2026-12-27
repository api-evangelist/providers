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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Uptake's customer-provisioned REST API. The gateway is live at api.uptake.com (AWS API Gateway behind Cloudflare) and answers every anonymous request with HTTP 403 ForbiddenException; a sibling gatewa
  name: Uptake Platform API
  slug: uptake-platform-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/uptake/hosts/uptake-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uptake-hosts.yml
- group: build
  href: https://artifacts.apis.io/uptake/integrations/uptake-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/uptake-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uptake/vendors/uptake-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uptake-vendors.yml
- group: build
  href: https://artifacts.apis.io/uptake/packages/uptake-packages.yml
  title: ''
  type: SDKs
  url: packages/uptake-packages.yml
- group: auth
  href: https://artifacts.apis.io/uptake/security/uptake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptake-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uptake.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/uptake_stock/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uptake
- group: start
  title: ''
  type: Login
  url: https://fleet.uptake.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/uptake-tech
- group: operate
  title: ''
  type: Support
  url: https://uptake.com/legal/support-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uptake.com/legal/lmaster-subscription-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uptake.com/privacy-notice/
- group: agent
  href: https://artifacts.apis.io/uptake/well-known/uptake-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uptake-well-known.yml
- group: auth
  href: https://artifacts.apis.io/uptake/authentication/uptake-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uptake-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uptake/scopes/uptake-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uptake-scopes.yml
- group: design
  href: https://artifacts.apis.io/uptake/conformance/uptake-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uptake-conformance.yml
- group: build
  href: https://artifacts.apis.io/uptake/packages/uptake-packages.yml
  title: ''
  type: Packages
  url: packages/uptake-packages.yml
- group: commercial
  href: https://artifacts.apis.io/uptake/terms/uptake-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uptake-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uptake/privacy/uptake-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uptake-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uptake/eligibility/uptake-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uptake-eligibility.yml
coverage:
  checked: '2026-10-20'
  detail: Uptake's former developer portal at developer.uptake.com now returns nginx 404 and its user guide and release notes are Google Sites that 302 to a Google account sign-in, so the only anonymous machine-readable surface left on the estate is the Okta OIDC discovery document at start.uptake.com; the live gateway at api.uptake.com answers 403 ForbiddenException on every path with no WWW-Authenticate challenge, and integration partners are told to hand their token to an Uptake account representative rather than read a spec.
  evidence:
  - status: 404
    url: https://developer.uptake.com/
  - status: 403
    url: https://api.uptake.com/openapi.json
  - status: 302
    url: https://sites.google.com/uptake.com/uptake-user-guide/home
  - status: 200
    url: https://start.uptake.com/.well-known/openid-configuration
  reason: customer-only-docs
  state: gated
created: '2026-08-05'
description: Uptake Technologies is a Chicago-based industrial AI and predictive-maintenance software company founded in 2014 by Eric Lefkofsky and Brad Keywell. Its SaaS platform ingests telematics, sensor, fluid-analysis and work-order data from heavy commercial fleets and industrial assets, then applies machine-learning failure models — backed by an Asset Strategy Library of roughly 800 equipment types and tens of thousands of failure modes acquired with Asset Performance Technologies in 2018 — to predict component failure before it happens. Products include Uptake Fleet and Radar (predictive maintenance alerts), Compass (work-order data cleansing), Fusion (operational-technology data to cloud) and Scout (rules-based alerting), delivered through the fleet.uptake.com web application, a Geotab Marketplace add-in, and a customer-provisioned REST API gateway at api.uptake.com. Bosch announced its acquisition of Uptake in March 2026.
image: https://avatars.githubusercontent.com/u/26656201?v=4
layout: provider
modified: '2026-08-05'
name: Uptake
nav: Providers
network: true
overview: 'Uptake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial AI, Predictive Maintenance, Asset Performance Management, and Fleet Management.


  Uptake''s developer surface includes engineering blog, support, authentication, and 18 more developer resources.'
random_paper: 10
scopes:
- name: Uptake Scopes
  scope_count: 7
  slug: uptake-scopes
  summary_line: 7 scopes
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uptake/uptake-2026-09-02T165127.png
security:
- kind: authentication
  name: Uptake Authentication
  slug: uptake-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Uptake Domain Security
  slug: uptake-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uptake
tags:
- Company
- Industrial AI
- Predictive Maintenance
- Asset Performance Management
- Fleet Management
- Telematics
- Machine Learning
- Industrial IoT
- Industrial
website: https://uptake.com/
---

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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API on Autodesk Platform Services (APS) exposing BuildingConnected preconstruction data — opportunities, bid packages, and users — versioned under /v2 and secured with Autodesk OAuth 2.0.
  name: BuildingConnected API
  slug: buildingconnected-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://construction.autodesk.com/products/buildingconnected/
- group: other
  href: https://artifacts.apis.io/buildingconnected/hosts/buildingconnected-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildingconnected-hosts.yml
- group: build
  href: https://artifacts.apis.io/buildingconnected/integrations/buildingconnected-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/buildingconnected-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/buildingconnected/vendors/buildingconnected-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildingconnected-vendors.yml
- group: auth
  href: https://artifacts.apis.io/buildingconnected/security/buildingconnected-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/buildingconnected-trust-center.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aps.autodesk.com/
- group: company
  title: ''
  type: Website
  url: https://www.buildingconnected.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://aps.autodesk.com/en/docs/buildingconnected/v2/developers_guide/basics/
- group: operate
  title: ''
  type: Support
  url: https://aps.autodesk.com/en/support/get-help
- group: company
  title: ''
  type: Blog
  url: https://aps.autodesk.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autodesk-platform-services
- group: commercial
  title: ''
  type: Pricing
  url: https://www.buildingconnected.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.buildingconnected.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autodesk.com/company/legal-notices-trademarks/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autodesk.com/company/legal-notices-trademarks/privacy-statement
- group: operate
  title: ''
  type: StatusPage
  url: https://health.autodesk.com/
- group: auth
  href: https://artifacts.apis.io/buildingconnected/authentication/buildingconnected-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buildingconnected-authentication.yml
- group: auth
  href: https://artifacts.apis.io/buildingconnected/scopes/buildingconnected-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/buildingconnected-scopes.yml
- group: agent
  href: https://artifacts.apis.io/buildingconnected/well-known/buildingconnected-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buildingconnected-well-known.yml
- group: design
  href: https://artifacts.apis.io/buildingconnected/conformance/buildingconnected-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buildingconnected-conformance.yml
- group: design
  href: https://artifacts.apis.io/buildingconnected/lifecycle/buildingconnected-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buildingconnected-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/buildingconnected/security/buildingconnected-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildingconnected-domain-security.yml
created: '2026-07-17'
description: BuildingConnected is a preconstruction and bid-management platform for the commercial construction industry, now part of Autodesk Construction Cloud. Its products — Bid Board Pro for general contractors and subcontractors, and TradeTapp for subcontractor risk qualification — help teams send, track, and manage bid invitations across the largest construction network in North America. Autodesk acquired BuildingConnected in 2018, and its data is accessible programmatically through the BuildingConnected API on Autodesk Platform Services (APS), a REST API secured with Autodesk's OAuth 2.0 (two-legged and three-legged) authentication and versioned under a /v2 URI path.
image: https://construction.autodesk.com/products/buildingconnected/
layout: provider
modified: '2026-07-18'
name: Buildingconnected
nav: Providers
network: true
overview: 'Buildingconnected is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Preconstruction, Bid Management, and Construction Technology.


  Buildingconnected''s developer surface includes getting-started guide, support, engineering blog, pricing, authentication, and 17 more developer resources.'
random_paper: 33
scopes:
- name: Buildingconnected Scopes
  scope_count: 16
  slug: buildingconnected-scopes
  summary_line: 16 scopes
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    base: 28.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.52
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 31.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buildingconnected/buildingconnected-2026-07-25T204053.png
security:
- kind: authentication
  name: Buildingconnected Authentication
  slug: buildingconnected-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Buildingconnected Domain Security
  slug: buildingconnected-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Buildingconnected Trust Center
  slug: buildingconnected-trust-center
  summary_line: GDPR
slug: buildingconnected
tags:
- Company
- Construction
- Preconstruction
- Bid Management
- Construction Technology
- Autodesk
- Autodesk Platform Services
- Subcontractor Management
website: https://www.buildingconnected.com/
---

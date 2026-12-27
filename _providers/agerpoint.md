---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Live REST/JSON API behind Agerpoint Cloud and the Agerpoint Capture apps, served from cloudapi.agerpoint.com on ASP.NET Core (Kestrel). Resource families observed on the public first-party web client '
  name: Agerpoint Cloud API
  slug: agerpoint-cloud-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.agerpoint.com
- group: start
  title: ''
  type: Login
  url: https://cloud.agerpoint.com
- group: operate
  title: ''
  type: Support
  url: https://www.agerpoint.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.agerpoint.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.agerpoint.com/blog?format=rss
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Agerpoint
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agerpoint.com/privacy-statements
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agerpoint.com/contracts
- group: agent
  href: https://artifacts.apis.io/agerpoint/well-known/agerpoint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agerpoint-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agerpoint/authentication/agerpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agerpoint-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agerpoint/scopes/agerpoint-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agerpoint-scopes.yml
- group: design
  href: https://artifacts.apis.io/agerpoint/conventions/agerpoint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agerpoint-conventions.yml
- group: design
  href: https://artifacts.apis.io/agerpoint/conformance/agerpoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agerpoint-conformance.yml
- group: auth
  href: https://artifacts.apis.io/agerpoint/security/agerpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agerpoint-domain-security.yml
- group: build
  href: https://artifacts.apis.io/agerpoint/packages/agerpoint-packages.yml
  title: ''
  type: Packages
  url: packages/agerpoint-packages.yml
- group: agent
  href: https://artifacts.apis.io/agerpoint/llms/agerpoint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agerpoint-llms.txt
- group: commercial
  href: https://artifacts.apis.io/agerpoint/plans/agerpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agerpoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agerpoint/rate-limits/agerpoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agerpoint-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/agerpoint/lifecycle/agerpoint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agerpoint-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/agerpoint/privacy/agerpoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agerpoint-privacy-policy.yml
coverage:
  checked: '2026-09-12'
  detail: 'Agerpoint''s only API is the console backend at cloudapi.agerpoint.com, where every path — including the OGC WMS endpoint at /api/maps/wms — answers HTTP 401 "WWW-Authenticate: Bearer" and requires an Auth0 token issued to a paying tenant, while www.agerpoint.com serves no /developers, /docs or /api page at all (404) and the tile service returns "RBAC: access denied".'
  evidence:
  - status: 401
    url: https://cloudapi.agerpoint.com/api/Capture/00000000-0000-0000-0000-000000000000
  - status: 401
    url: https://cloudapi.agerpoint.com/api/maps/wms?service=WMS&request=GetCapabilities
  - status: 404
    url: https://www.agerpoint.com/developers
  - status: 404
    url: https://cloudapi.agerpoint.com/swagger/v1/swagger.json
  - status: 403
    url: https://tiles.agerpoint.com/conformance
  reason: customer-only-docs
  state: gated
created: '2026-09-12'
description: 'Agerpoint is a spatial-intelligence company in Research Triangle Park, North Carolina that turns real-world field data into AI-derived crop, tree and land measurements. Its Capture mobile app builds full-resolution 3D digital twins of plants from a smartphone or tablet video, and Agerpoint Cloud — a spatial data management and analytics platform — fuses those captures with LiDAR, drone imagery, satellite data, sensors and equipment telemetry to derive plant metrics through a machine-learning pipeline for yield estimation, disease detection, carbon sequestration and biodiversity assessment. The platform is backed by a live REST API at cloudapi.agerpoint.com covering captures, projects, layers, geometry collections, image mosaics, Gaussian-splat models, analytic requests and pipeline jobs, secured by OAuth 2.0 / OIDC bearer tokens from an Auth0 tenant. That API is currently a customer-only surface: it powers the first-party console and mobile apps, and Agerpoint publishes no
  public developer portal, reference, or machine-readable contract for it. The company also sells API-integration and custom software development as professional services.'
image: https://static1.squarespace.com/static/606493cd17d20236b6ecab96/t/6a43fbdcb741a94a56e4ea61/1782840284360/ap-social-sharing-image.png?format=1500w
layout: provider
modified: '2026-09-12'
name: Agerpoint
nav: Providers
network: true
overview: 'Agerpoint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Geospatial, Remote Sensing, Digital Twin, and LiDAR.


  Agerpoint''s developer surface includes support, engineering blog, authentication, and 17 more developer resources.'
plans:
- name: Agerpoint Plans Pricing
  plan_count: 0
  slug: agerpoint-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Agerpoint Rate Limits
  slug: agerpoint-rate-limits
scopes:
- name: Agerpoint Scopes
  scope_count: 14
  slug: agerpoint-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 21.3
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/agerpoint/agerpoint-2026-10-11T093111.png
security:
- kind: authentication
  name: Agerpoint Authentication
  slug: agerpoint-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agerpoint Domain Security
  slug: agerpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agerpoint
tags:
- Agriculture
- Geospatial
- Remote Sensing
- Digital Twin
- LiDAR
- Point Cloud
- Carbon Measurement
- Forestry
- Machine Learning
- Spatial Analytics
- Company
website: https://www.agerpoint.com
---

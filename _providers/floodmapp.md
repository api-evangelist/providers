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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated flood forecasting and impact data delivered as GIS-native OGC WMS/WFS feeds, secured by AWS Cognito OAuth2/OIDC. Access is provisioned per customer; there is no public self-service devel
  name: FloodMapp Flood Intelligence API
  slug: floodmapp-flood-intelligence-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.floodmapp.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.floodmapp.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.floodmapp.com
- group: operate
  title: ''
  type: Support
  url: https://www.floodmapp.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.floodmapp.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.floodmapp.com/general-4
- group: start
  title: ''
  type: Login
  url: https://login.floodmapp.com
- group: agent
  href: https://artifacts.apis.io/floodmapp/mcp/floodmapp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/floodmapp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/floodmapp/llms/floodmapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floodmapp-llms.txt
- group: auth
  href: https://artifacts.apis.io/floodmapp/authentication/floodmapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/floodmapp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/floodmapp/scopes/floodmapp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/floodmapp-scopes.yml
- group: agent
  href: https://artifacts.apis.io/floodmapp/well-known/floodmapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/floodmapp-well-known.yml
- group: design
  href: https://artifacts.apis.io/floodmapp/conformance/floodmapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/floodmapp-conformance.yml
- group: auth
  href: https://artifacts.apis.io/floodmapp/conformance/floodmapp-conformance.yml
  title: ''
  type: Compliance
  url: conformance/floodmapp-conformance.yml
- group: auth
  href: https://artifacts.apis.io/floodmapp/security/floodmapp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/floodmapp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/floodmapp/security/floodmapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floodmapp-domain-security.yml
- group: other
  href: https://artifacts.apis.io/floodmapp/privacy/floodmapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/floodmapp-privacy-policy.yml
created: '2026-07-17'
description: FloodMapp is a flood intelligence technology company that provides real-time, impact-based flood forecasting and mapping for emergency managers, government agencies, and critical infrastructure operators. Its AI-driven hydrology and hydraulics models deliver street-level (1-meter resolution) flood impact forecasts, updated hourly, 24/7/365, using live rainfall, river and coastal gauge networks, and terrain data. Capabilities ship as three products — ForeCast (predictive), NowCast (real-time), and PostCast (post-event) — packaged into PREPARE and RESPOND solutions. FloodMapp delivers its data as GIS-native live feeds (OGC WMS/WFS layers) that integrate directly into Esri ArcGIS, ArcGIS Online, Google, Mapbox, and QGIS. The authenticated API surface at api.floodmapp.com is protected by AWS Cognito OAuth2/OIDC. FloodMapp is SOC 2 Type II certified and serves customers across the United States and Australia.
image: https://www.floodmapp.com
layout: provider
mcp_servers:
- description: 'FloodMapp''s public website exposes a Model Context Protocol (MCP) endpoint via the Wix Site MCP platform. It provides live, up-to-date public site content and business-solution APIs to AI agents with '
  name: FloodMapp MCP Server
  slug: floodmapp-site
modified: '2026-10-06'
name: FloodMapp
nav: Providers
network: true
overview: 'FloodMapp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flood Intelligence, Flood Forecasting, Geospatial, and GIS.


  FloodMapp''s developer surface includes engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 2
scopes:
- name: FloodMapp Scopes
  scope_count: 1
  slug: floodmapp-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 20.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.73
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.7
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/floodmapp/floodmapp-2026-07-25T214818.png
security:
- kind: authentication
  name: FloodMapp Authentication
  slug: floodmapp-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: FloodMapp Domain Security
  slug: floodmapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FloodMapp Trust Center
  slug: floodmapp-trust-center
  summary_line: SOC 2 Type II
slug: floodmapp
tags:
- Company
- Flood Intelligence
- Flood Forecasting
- Geospatial
- GIS
- Emergency Management
- Climate Risk
- Machine Learning
- Hydrology
website: https://www.floodmapp.com
---

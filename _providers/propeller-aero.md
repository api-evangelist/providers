---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Propeller Aero Agentic Access
  operation_count: 17
  slug: propeller-aero-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- baseURL: https://api.propelleraero.com/v1
  baseurl_source: declared
  description: Top-level accounts that own sites, workspaces, and surveys.
  name: Propeller Aero Organizations API
  slug: propeller-aero-organizations-api
- baseURL: https://api.propelleraero.com/v1
  baseurl_source: declared
  description: DirtMate position-monitoring configs and recorded epochs.
  name: Propeller Aero Position Monitoring API
  slug: propeller-aero-position-monitoring-api
- baseURL: https://api.propelleraero.com/v1
  baseurl_source: declared
  description: User-defined polygons, lines, and points drawn in a workspace.
  name: Propeller Aero Shapes API
  slug: propeller-aero-shapes-api
- baseURL: https://api.propelleraero.com/v1
  baseurl_source: declared
  description: Survey projects (job sites) within an organization.
  name: Propeller Aero Sites API
  slug: propeller-aero-sites-api
- baseURL: https://api.propelleraero.com/v1
  baseurl_source: declared
  description: Individual drone survey captures and their downloadable files.
  name: Propeller Aero Surveys API
  slug: propeller-aero-surveys-api
- baseURL: https://api.propelleraero.com/v1
  baseurl_source: declared
  description: Calculated measurements (volumes, distances, areas) tied to a shape.
  name: Propeller Aero Widgets API
  slug: propeller-aero-widgets-api
- baseURL: https://api.propelleraero.com/v1
  baseurl_source: declared
  description: Analysis contexts within a site that hold shapes and widgets.
  name: Propeller Aero Workspaces API
  slug: propeller-aero-workspaces-api
artifact_total: 22
collections:
- collection_type: open
  name: Propeller Public Organizations API
  slug: open-propeller-aero-organizations-api
- collection_type: open
  name: Propeller Public Organizations Position Monitoring API
  slug: open-propeller-aero-position-monitoring-api
- collection_type: open
  name: Propeller Public Organizations Shapes API
  slug: open-propeller-aero-shapes-api
- collection_type: open
  name: Propeller Public Organizations Sites API
  slug: open-propeller-aero-sites-api
- collection_type: open
  name: Propeller Public Organizations Surveys API
  slug: open-propeller-aero-surveys-api
- collection_type: open
  name: Propeller Public Organizations Widgets API
  slug: open-propeller-aero-widgets-api
- collection_type: open
  name: Propeller Public Organizations Workspaces API
  slug: open-propeller-aero-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/propeller-aero/capabilities/propeller-aero-capability-edges.yml
  title: Propeller Aero Business Capability Map
  type: CapabilityMap
  url: capabilities/propeller-aero-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propeller-aero/agentic-access/propeller-aero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propeller-aero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/propeller-aero/security/propeller-aero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/propeller-aero-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/propeller-aero/security/propeller-aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propeller-aero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/propeller-aero/authentication/propeller-aero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propeller-aero-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/propeller-aero
- group: company
  title: ''
  type: Website
  url: https://www.propelleraero.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PropellerAero
- group: docs
  title: ''
  type: Documentation
  url: https://propelleraero.readme.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://propelleraero.readme.io/reference
- group: operate
  title: ''
  type: Support
  url: https://help.propelleraero.com/hc/en-us/articles/19383843944599-Using-Propeller-API
- group: commercial
  href: https://artifacts.apis.io/propeller-aero/plans/propeller-aero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propeller-aero-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/propeller-aero/rate-limits/propeller-aero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/propeller-aero-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/propeller-aero/finops/propeller-aero-finops.yml
  title: ''
  type: FinOps
  url: finops/propeller-aero-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.propelleraero.com/blog/
- group: other
  href: https://artifacts.apis.io/propeller-aero/compliance/propeller-aero-compliance.yml
  title: ''
  type: Attestations
  url: compliance/propeller-aero-compliance.yml
created: '2026-07-04'
description: Propeller Aero is a drone survey and earthworks analytics platform for construction, mining, aggregates, and waste sites. Teams fly a drone, process imagery with Propeller's AeroPoints ground control and photogrammetry pipeline, and get accurate 3D site surveys, terrain models, volumes, and progress tracking in the Propeller Platform. The Propeller Public API is a paid, premium feature (available on higher tiers such as Scale) that gives programmatic, read-oriented access to organizations, sites, workspaces, surveys, downloadable survey files (orthophotos, terrain, point clouds), user-defined shapes and their calculated widgets (volumes, distances, areas), and DirtMate position-monitoring data. It is a REST API over HTTPS authenticated with a Bearer access token or via OpenID Connect.
finops:
- has_sources: true
  method: generated
  name: Propeller Aero Finops
  primary_unit: ''
  service_category: Analytics
  slug: propeller-aero-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/propeller-aero.png
layout: provider
modified: '2026-07-04'
name: Propeller Aero
nav: Providers
network: true
overview: 'Propeller Aero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Organizations API, Position Monitoring API, Shapes API, and 4 more. Tagged areas include Drone Survey, Geospatial, Earthworks, Construction, and Mining.


  The Propeller Aero catalog on APIs.io includes 1 Spectral governance ruleset.


  Propeller Aero''s developer surface includes authentication, documentation, API reference, support, engineering blog, and 11 more developer resources.'
plans:
- name: Propeller Aero Plans Pricing
  plan_count: 3
  slug: propeller-aero-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Propeller Aero Rate Limits
  slug: propeller-aero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Propeller Aero API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: propeller-aero-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 52.1
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/propeller-aero/propeller-aero-2026-09-02T152151.png
security:
- kind: authentication
  name: Propeller Aero Authentication
  slug: propeller-aero-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: Propeller Aero Domain Security
  slug: propeller-aero-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Propeller Aero Trust Center
  slug: propeller-aero-trust-center
  summary_line: SOC 2, GDPR
slug: propeller-aero
tags:
- Drone Survey
- Geospatial
- Earthworks
- Construction
- Mining
- Photogrammetry
- Surveying
- Analytics
website: https://www.propelleraero.com/
---

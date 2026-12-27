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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.car-cutter.com
  baseurl_source: declared
  description: Asynchronous API
  name: Meero Asynchronous API
  slug: meero-asynchronous-api
- baseURL: https://api.car-cutter.com
  baseurl_source: declared
  description: Feature API
  name: Meero Feature API
  slug: meero-feature-api
- baseURL: https://api.car-cutter.com
  baseurl_source: declared
  description: Synchronous API
  name: Meero Synchronous API
  slug: meero-synchronous-api
- baseURL: https://api.car-cutter.com
  baseurl_source: declared
  description: Vehicle API
  name: Meero Vehicle API
  slug: meero-vehicle-api
artifact_total: 15
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.carcutter.com/feed/
- group: other
  href: https://artifacts.apis.io/meero/overlays/meero-carcutter-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meero-carcutter-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/meero/security/meero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/meero/authentication/meero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meero-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.carcutter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.car-cutter.com/doc/api.html
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.car-cutter.com/doc/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.car-cutter.com/doc/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/carcutter/carcutter-api-samples
- group: operate
  title: ''
  type: Support
  url: https://www.carcutter.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.carcutter.com/resources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carcutter
- group: start
  title: ''
  type: SignUp
  url: https://www.carcutter.com/book-a-demo/
- group: start
  title: ''
  type: Login
  url: https://hub.car-cutter.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carcutter.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carcutter.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://carcutter.statuspage.io/
- group: agent
  href: https://artifacts.apis.io/meero/llms/meero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meero-llms.txt
- group: agent
  href: https://artifacts.apis.io/meero/well-known/meero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meero-well-known.yml
- group: agent
  href: https://artifacts.apis.io/meero/mcp/meero-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meero-mcp.yml
- group: build
  href: https://artifacts.apis.io/meero/mcp/meero-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/meero-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/meero/scopes/meero-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/meero-scopes.yml
- group: design
  href: https://artifacts.apis.io/meero/conformance/meero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meero-conformance.yml
- group: design
  href: https://artifacts.apis.io/meero/errors/meero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meero/lifecycle/meero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meero-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/meero/conventions/meero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meero-conventions.yml
- group: design
  href: https://artifacts.apis.io/meero/data-model/meero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meero-data-model.yml
- group: build
  href: https://artifacts.apis.io/meero/packages/meero-packages.yml
  title: ''
  type: Packages
  url: packages/meero-packages.yml
- group: design
  href: https://artifacts.apis.io/meero/components/meero-components.yml
  title: ''
  type: Components
  url: components/meero-components.yml
- group: start
  href: https://artifacts.apis.io/meero/sandbox/meero-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/meero-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/meero/changelog/meero-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/meero-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/meero/plans/meero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meero-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/meero/rate-limits/meero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meero-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/meero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-08-25'
description: 'Meero is the Paris-founded AI visual-content company that rebranded to Diffusely in December 2024 after pivoting away from on-demand photography marketplaces toward vertical AI imaging software. Its surviving operating brand is CarCutter (DIFFUSELY Austria GmbH, whose API host still returns the copyright line "(c) 2026 Meero Austria GmbH"), a B2B vehicle merchandising platform used by dealership groups, OEMs and used-vehicle marketplaces for guided capture, AI backgrounding, 360 spins, feature hotspots and automated publishing. The public developer surface is the Car-Cutter API (OpenAPI 3.1, bearer token, api.car-cutter.com), a keyless public demo endpoint, an OAuth-gated remote MCP server, a WebPlayer web-component family on npm, and a Statuspage. Two former Diffusely verticals have since left the group: autoRetouch merged into Grand Shooting (February 2026) and ProperShot joined Nodalview, so neither of their APIs is attributed here.'
finops:
- has_sources: true
  method: derived
  name: Meero Finops
  primary_unit: ''
  service_category: ''
  slug: meero-finops
  template: true
image: https://www.carcutter.com/wp-content/themes/carcutter/img/car-cutter-logo-25.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.carcutter.com requiring OAuth.
  name: CarCutter MCP Server
  slug: carcutter-mcp-server
modified: '2026-10-06'
name: Meero
nav: Providers
network: true
overview: 'Meero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Asynchronous API, Feature API, Synchronous API, and 1 more. Tagged areas include Automotive, Image, Artificial Intelligence, Computer Vision, and Photography.


  The Meero catalog on APIs.io includes 1 Spectral governance ruleset.


  Meero''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 27 more developer resources.'
plans:
- name: Meero Plans Pricing
  plan_count: 0
  slug: meero-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Meero Rate Limits
  slug: meero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Meero API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: meero-rules
scopes:
- name: Meero Scopes
  scope_count: 1
  slug: meero-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.88
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 51.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: site-plugin
    skills: derived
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
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/meero/meero-2026-09-02T150502.png
security:
- kind: authentication
  name: Meero Authentication
  slug: meero-authentication
  summary_line: http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Meero Domain Security
  slug: meero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: carcutter-async-image-processing
  slug: meero-async-image-processing
  url: https://artifacts.apis.io/meero/skills/meero-async-image-processing.md
- name: carcutter-vehicle-feature-hotspots
  slug: meero-vehicle-feature-hotspots
  url: https://artifacts.apis.io/meero/skills/meero-vehicle-feature-hotspots.md
- name: carcutter-vehicle-inventory-sync
  slug: meero-vehicle-inventory-sync
  url: https://artifacts.apis.io/meero/skills/meero-vehicle-inventory-sync.md
slug: meero
tags:
- Automotive
- Image
- Artificial Intelligence
- Computer Vision
- Photography
- Media Processing
- E-Commerce
- Vehicle Merchandising
- Company
website: https://www.carcutter.com/
---

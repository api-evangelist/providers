---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://core-v1.carbon.prod.andersonopt.com
  baseurl_source: declared
  description: The Asset API from PVcase — 14 operation(s) for asset.
  name: PVcase Asset API
  slug: pvcase-asset-api
- baseURL: https://core-v1.carbon.prod.andersonopt.com
  baseurl_source: declared
  description: The Company API from PVcase — 9 operation(s) for company.
  name: PVcase Company API
  slug: pvcase-company-api
- baseURL: https://core-v1.carbon.prod.andersonopt.com
  baseurl_source: declared
  description: The Project API from PVcase — 12 operation(s) for project.
  name: PVcase Project API
  slug: pvcase-project-api
- baseURL: https://core-v1.carbon.prod.andersonopt.com
  baseurl_source: declared
  description: The Team API from PVcase — 2 operation(s) for team.
  name: PVcase Team API
  slug: pvcase-team-api
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/pvcase/authentication/pvcase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pvcase-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pvcase/security/pvcase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pvcase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pvcase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pvcase-prospect.gitbook.io/pvcase-prospect-user-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://pvcase-prospect.gitbook.io/pvcase-prospect-user-documentation/prospect/advanced-tools/api-future-offering/api-reference-future-offering
- group: start
  title: ''
  type: GettingStarted
  url: https://pvcase-prospect.gitbook.io/pvcase-prospect-user-documentation/prospect/advanced-tools/api-future-offering/quick-start-future-offering
- group: operate
  title: ''
  type: Support
  url: https://help.pvcase.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.pvcase.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://pvcase.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pvcase.com/pricing-plans
- group: start
  title: ''
  type: SignUp
  url: https://prospect.pvcase.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pvcase.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://pvcase.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://pvcase.com/trust-center
- group: agent
  href: https://artifacts.apis.io/pvcase/llms/pvcase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pvcase-llms.txt
- group: design
  href: https://artifacts.apis.io/pvcase/conventions/pvcase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pvcase-conventions.yml
- group: design
  href: https://artifacts.apis.io/pvcase/errors/pvcase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pvcase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pvcase/lifecycle/pvcase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pvcase-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pvcase/changelog/pvcase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pvcase-changelog.yml
- group: operate
  href: https://artifacts.apis.io/pvcase/rate-limits/pvcase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pvcase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pvcase/plans/pvcase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pvcase-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pvcase/conformance/pvcase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pvcase-conformance.yml
- group: design
  href: https://artifacts.apis.io/pvcase/data-model/pvcase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pvcase-data-model.yml
- group: agent
  href: https://artifacts.apis.io/pvcase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/pvcase/packages/pvcase-packages.yml
  title: ''
  type: Packages
  url: packages/pvcase-packages.yml
- group: other
  href: https://artifacts.apis.io/pvcase/overlays/pvcase-anderson-optimization-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pvcase-anderson-optimization-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pvcase/privacy/pvcase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pvcase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pvcase/compliance/pvcase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pvcase-compliance.yml
created: '2026-08-26'
description: 'PVcase is a Lithuanian solar engineering software company building an end-to-end platform for utility-scale and commercial photovoltaic project development, covering site prospecting, land and grid screening, ground-mount and roof-mount PV layout design, terrain-aware engineering and energy yield simulation. Its product family includes PVcase Prospect (site selection, parcel and landowner data, interconnection capacity and buildable-area analysis, built on the Anderson Optimization platform it acquired in June 2023), PVcase Ground Mount and Roof Mount (AutoCAD-based PV layout design), and PVcase Yield (energy simulation). The developer surface is narrow and early: a beta REST API for PVcase Prospect, documented under "Advanced tools" in the Prospect GitBook documentation as an Anderson Optimization API with an OpenAPI 3.0.3 description covering teams, projects and geospatial assets, offered to enterprise customers alongside a read-only WMS layer and SSO.'
finops:
- has_sources: true
  method: derived
  name: PVcase Finops
  primary_unit: ''
  service_category: ''
  slug: pvcase-finops
  template: true
image: https://pvcase.com/favicon.ico
layout: provider
modified: '2026-08-26'
name: PVcase
nav: Providers
network: true
overview: 'PVcase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Asset API, Company API, Project API, and 1 more. Tagged areas include Solar, Energy, Renewable Energy, Photovoltaics, and Geospatial.


  The PVcase catalog on APIs.io includes 1 Spectral governance ruleset.


  PVcase''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: PVcase Plans Pricing
  plan_count: 1
  slug: pvcase-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: PVcase Rate Limits
  slug: pvcase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: PVcase API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 7
  slug: pvcase-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.2
      score: 17.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.25
  coverage:
    artifact_dirs: 31
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 13.6
    contract_quality: 49.9
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lithuania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 42.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pvcase/pvcase-2026-09-02T152352.png
security:
- kind: authentication
  name: PVcase Authentication
  slug: pvcase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PVcase Domain Security
  slug: pvcase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PVcase Vulnerability Disclosure
  slug: pvcase-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PVcase Trust Center
  slug: pvcase-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, SOC 3
skill_count: 2
skills:
- name: pvcase-inventory-grid-assets
  slug: pvcase-inventory-grid-assets
  url: https://artifacts.apis.io/pvcase/skills/pvcase-inventory-grid-assets.md
- name: pvcase-screen-project-pipeline
  slug: pvcase-screen-project-pipeline
  url: https://artifacts.apis.io/pvcase/skills/pvcase-screen-project-pipeline.md
slug: pvcase
tags:
- Solar
- Energy
- Renewable Energy
- Photovoltaics
- Geospatial
- Site Selection
- Engineering Design
- Simulation
- Project Development
- CAD
website: https://pvcase.com/
---

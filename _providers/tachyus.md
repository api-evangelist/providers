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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://your-organization.tachyus.com/api/v1
  baseurl_source: declared
  description: Daily/monthly production records for a well.
  name: Tachyus Production Data API
  slug: tachyus-production-data-api
- baseURL: https://your-organization.tachyus.com/api/v1
  baseurl_source: declared
  description: Projects map to a specific geographic or operational asset.
  name: Tachyus Projects API
  slug: tachyus-projects-api
- baseURL: https://your-organization.tachyus.com/api/v1
  baseurl_source: declared
  description: Wells belong to projects.
  name: Tachyus Wells API
  slug: tachyus-wells-api
artifact_total: 13
collections:
- collection_type: open
  name: Tachapps Production Data API
  slug: open-tachyus-production-data-api
- collection_type: open
  name: Tachapps Production Data Projects API
  slug: open-tachyus-projects-api
- collection_type: open
  name: Tachapps Production Data Wells API
  slug: open-tachyus-wells-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tachyus.com/press
- group: company
  title: ''
  type: Website
  url: https://tachyus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tachyus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tachyus.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tachyus.com/api/introduction.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tachyus.com/guide/getting-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tachyus
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tachyus.com/_files/ugd/3ab73f_d653d64a6d4640b3a35762afb01ac3ef.pdf
- group: operate
  href: https://artifacts.apis.io/tachyus/changelog/tachyus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tachyus-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tachyus/authentication/tachyus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tachyus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tachyus/scopes/tachyus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tachyus-scopes.yml
- group: operate
  href: https://artifacts.apis.io/tachyus/rate-limits/tachyus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tachyus-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tachyus/errors/tachyus-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tachyus-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tachyus/conventions/tachyus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tachyus-conventions.yml
- group: design
  href: https://artifacts.apis.io/tachyus/lifecycle/tachyus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tachyus-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tachyus/lifecycle/tachyus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tachyus-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tachyus/mcp/tachyus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tachyus-mcp.yml
- group: design
  href: https://artifacts.apis.io/tachyus/data-model/tachyus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tachyus-data-model.yml
- group: other
  href: https://artifacts.apis.io/tachyus/overlays/tachyus-tachapps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tachyus-tachapps-overlay.yaml
- group: design
  href: https://artifacts.apis.io/tachyus/conformance/tachyus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tachyus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tachyus/security/tachyus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tachyus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tachyus/llms/tachyus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tachyus-llms.txt
- group: agent
  href: https://artifacts.apis.io/tachyus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/tachyus/privacy/tachyus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tachyus-privacy-policy.yml
created: '2026-07-17'
description: Tachyus provides AI-powered operational optimization and greenhouse-gas emissions management software for the energy and industrial sectors, combining data, reservoir physics, and machine learning. Its Tachapps platform spans Strateon (production and injection allocation), Aqueon (conventional reservoir management and optimization), and Aurion (GHG emissions accounting, monitoring, forecasting, and regulatory reporting). The Tachapps REST API (v1) is organized around Projects, Wells, and Production Data, using Bearer API-token authentication with scopes, JSON over HTTPS, cursor-based pagination, and per-plan rate limits.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tachyus.png
layout: provider
modified: '2026-10-06'
name: Tachyus
nav: Providers
network: true
overview: 'Tachyus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Production Data API, Projects API, and Wells API. Tagged areas include Company, Energy, Oil and Gas, Reservoir Management, and Production Optimization.


  The Tachyus catalog on APIs.io includes 1 Spectral governance ruleset.


  Tachyus'' developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, authentication, and 18 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 3
  name: Tachyus Rate Limits
  slug: tachyus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Tachyus API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 1
  slug: tachyus-rules
scopes:
- name: Tachyus Scopes
  scope_count: 6
  slug: tachyus-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 13.2
      score: 20.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.33
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 18.7
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 27.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tachyus/tachyus-2026-08-17T082238.png
security:
- kind: authentication
  name: Tachyus Authentication
  slug: tachyus-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tachyus Domain Security
  slug: tachyus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Ingest and read well production data
  slug: tachyus-ingest-and-read-production
  url: https://artifacts.apis.io/tachyus/skills/tachyus-ingest-and-read-production.md
- name: Onboard a project and its wells
  slug: tachyus-onboard-project-and-wells
  url: https://artifacts.apis.io/tachyus/skills/tachyus-onboard-project-and-wells.md
slug: tachyus
tags:
- Company
- Energy
- Oil and Gas
- Reservoir Management
- Production Optimization
- Emissions Management
- Machine Learning
- Analytics
website: https://tachyus.com
---

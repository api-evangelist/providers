---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Formlabs Agentic Access
  operation_count: 16
  slug: formlabs-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- description: 'Local-network REST API served by the PreFormServer application for automating job preparation (import, auto-orient, auto-support, auto-layout, hollow, label), scene management, print-time estimation, '
  name: Formlabs Local API (PreFormServer)
  slug: formlabs-local-api
- baseURL: https://api.formlabs.com/developer/v1
  baseurl_source: declared
  description: The Consumables API from Formlabs — 2 operation(s) for consumables.
  name: Formlabs Consumables API
  slug: formlabs-consumables-api
- baseURL: https://api.formlabs.com/developer/v1
  baseurl_source: declared
  description: The Events API from Formlabs — 1 operation(s) for events.
  name: Formlabs Events API
  slug: formlabs-events-api
- baseURL: https://api.formlabs.com/developer/v1
  baseurl_source: declared
  description: The Groups API from Formlabs — 5 operation(s) for groups.
  name: Formlabs Groups API
  slug: formlabs-groups-api
- baseURL: https://api.formlabs.com/developer/v1
  baseurl_source: declared
  description: The Printers API from Formlabs — 2 operation(s) for printers.
  name: Formlabs Printers API
  slug: formlabs-printers-api
- baseURL: https://api.formlabs.com/developer/v1
  baseurl_source: declared
  description: The Prints API from Formlabs — 2 operation(s) for prints.
  name: Formlabs Prints API
  slug: formlabs-prints-api
artifact_total: 20
collections:
- collection_type: open
  name: Formlabs Web Consumables API
  slug: open-formlabs-consumables-api
- collection_type: open
  name: Formlabs Web Consumables Events API
  slug: open-formlabs-events-api
- collection_type: open
  name: Formlabs Web Consumables Groups API
  slug: open-formlabs-groups-api
- collection_type: open
  name: Formlabs Web Consumables Printers API
  slug: open-formlabs-printers-api
- collection_type: open
  name: Formlabs Web Consumables Prints API
  slug: open-formlabs-prints-api
- collection_type: open
  name: Formlabs Web API
  slug: open-formlabs
common:
- group: agent
  href: https://artifacts.apis.io/formlabs/agentic-access/formlabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formlabs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/formlabs/security/formlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formlabs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/formlabs/authentication/formlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formlabs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/formlabs/scopes/formlabs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/formlabs-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Formlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/formlabs
- group: company
  title: ''
  type: Website
  url: https://formlabs.com
- group: other
  title: ''
  type: DeveloperPlatform
  url: https://formlabs.com/materials/developer-platform/
- group: docs
  title: ''
  type: Documentation
  url: https://support.formlabs.com/s/topic/Developer-Portal
- group: commercial
  href: https://artifacts.apis.io/formlabs/plans/formlabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formlabs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/formlabs/rate-limits/formlabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formlabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formlabs/finops/formlabs-finops.yml
  title: ''
  type: FinOps
  url: finops/formlabs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://formlabs.com/blog/
created: '2026-06-20'
description: Formlabs designs and manufactures desktop and industrial 3D printers (SLA and SLS), materials, and software (PreForm, Dashboard). Its developer platform exposes the Formlabs Web API (Dashboard Developer API) for remote monitoring and management of Internet-connected printers, prints, consumables, events, and printer groups, plus a Local API (PreFormServer) for local-network job preparation and printer control.
finops:
- has_sources: true
  method: generated
  name: Formlabs Finops
  primary_unit: ''
  service_category: Manufacturing and Hardware
  slug: formlabs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/formlabs.png
layout: provider
modified: '2026-06-20'
name: Formlabs
nav: Providers
network: true
overview: 'Formlabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Consumables API, Events API, Groups API, and 3 more. Tagged areas include 3D Printing, SLA, SLS, Hardware, and Dashboards.


  The Formlabs catalog on APIs.io includes 1 Spectral governance ruleset.


  Formlabs'' developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Formlabs Plans Pricing
  plan_count: 2
  slug: formlabs-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Formlabs Rate Limits
  slug: formlabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Formlabs API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: formlabs-rules
scopes:
- name: Formlabs Scopes
  scope_count: 1
  slug: formlabs-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 38.4
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/formlabs/formlabs-2026-06-20T181439.png
security:
- kind: authentication
  name: Formlabs Authentication
  slug: formlabs-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Formlabs Domain Security
  slug: formlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: formlabs
tags:
- 3D Printing
- SLA
- SLS
- Hardware
- Dashboards
website: https://formlabs.com
---

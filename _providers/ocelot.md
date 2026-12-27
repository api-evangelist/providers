---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Ocelot Agentic Access
  operation_count: 4
  slug: ocelot-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: Ocelot is an open-source .NET API Gateway that provides routing, authentication, authorization, rate limiting, load balancing, caching, and service discovery for microservices architectures. It is con
  name: Ocelot API Gateway
  slug: ocelot-gateway
- baseURL: http://localhost:5000
  baseurl_source: spec
  description: Obtain access tokens for the Administration API
  name: Ocelot Authentication API
  slug: ocelot-authentication-api
- baseURL: http://localhost:5000
  baseurl_source: spec
  description: Clear output cache regions
  name: Ocelot Cache API
  slug: ocelot-cache-api
- baseURL: http://localhost:5000
  baseurl_source: spec
  description: Read and update the active gateway configuration
  name: Ocelot Configuration API
  slug: ocelot-configuration-api
artifact_total: 15
collections:
- collection_type: open
  name: Ocelot Administration API
  slug: open-ocelot-administration
- collection_type: open
  name: Ocelot Administration Authentication API
  slug: open-ocelot-authentication-api
- collection_type: open
  name: Ocelot Administration Authentication Cache API
  slug: open-ocelot-cache-api
- collection_type: open
  name: Ocelot Administration Authentication Configuration API
  slug: open-ocelot-configuration-api
common:
- group: commercial
  href: https://artifacts.apis.io/ocelot/plans/ocelot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ocelot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ocelot/rate-limits/ocelot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ocelot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ocelot/finops/ocelot-finops.yml
  title: ''
  type: FinOps
  url: finops/ocelot-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ThreeMammals/Ocelot/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ThreeMammals/Ocelot/blob/develop/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ThreeMammals/Ocelot/blob/develop/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ThreeMammals/Ocelot/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/ocelot/agentic-access/ocelot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ocelot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ocelot/security/ocelot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocelot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ocelot/authentication/ocelot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ocelot-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ocelot.readthedocs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ocelot.readthedocs.io/en/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://ocelot.readthedocs.io/en/latest/introduction/gettingstarted.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ThreeMammals/Ocelot/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThreeMammals/Ocelot
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ThreeMammals/Ocelot
- group: operate
  title: ''
  type: Community
  url: https://github.com/ThreeMammals/Ocelot/discussions
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/ThreeMammals/Ocelot/issues
- group: build
  title: ''
  type: SDKs
  url: https://www.nuget.org/packages/Ocelot
created: '2026-03-16'
description: Ocelot is an open-source API Gateway built with .NET for microservices architectures. It provides routing, authentication, rate limiting, load balancing, and service discovery features for managing and securing APIs in .NET ecosystems.
finops:
- has_sources: false
  method: generated
  name: Ocelot Finops
  primary_unit: request
  service_category: API
  slug: ocelot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ocelot.png
layout: provider
modified: '2026-05-19'
name: Ocelot
nav: Providers
network: true
overview: 'Ocelot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Cache API, Configuration API, and 1 more. Tagged areas include .NET, API Gateway, Microservices, and Open Source.


  The Ocelot catalog on APIs.io includes 1 Spectral governance ruleset.


  Ocelot''s developer surface includes authentication, documentation, getting-started guide, changelog, and 15 more developer resources.'
plans:
- name: Ocelot Plans Pricing
  plan_count: 3
  slug: ocelot-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Ocelot Rate Limits
  slug: ocelot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Ocelot API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: ocelot-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 3.11
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.2
    developer_ergonomics: 51.2
    discoverability: 48.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ocelot/ocelot-2026-06-20T190607.png
security:
- kind: authentication
  name: Ocelot Authentication
  slug: ocelot-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ocelot Domain Security
  slug: ocelot-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ocelot
tags:
- .NET
- API Gateway
- Microservices
- Open Source
website: https://ocelot.readthedocs.io/
---

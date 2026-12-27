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
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: OptScale Agentic Access
  operation_count: 16
  slug: optscale-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: User authentication and token management
  name: OptScale Authentication API
  slug: optscale-authentication-api
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: Cloud account connections (AWS, Azure, GCP, Alibaba, Kubernetes)
  name: OptScale Cloud Accounts API
  slug: optscale-cloud-accounts-api
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: Organization employees and roles
  name: OptScale Employees API
  slug: optscale-employees-api
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: Cost reporting and expense breakdowns
  name: OptScale Expenses API
  slug: optscale-expenses-api
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: Optimization checklist runs and results
  name: OptScale Optimizations API
  slug: optscale-optimizations-api
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: Organization management
  name: OptScale Organizations API
  slug: optscale-organizations-api
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: Budget pools and limits
  name: OptScale Pools API
  slug: optscale-pools-api
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: Cost optimization recommendations
  name: OptScale Recommendations API
  slug: optscale-recommendations-api
- baseURL: https://my.optscale.com/restapi/v2
  baseurl_source: declared
  description: Cloud resources and assignment rules
  name: OptScale Resources API
  slug: optscale-resources-api
artifact_total: 26
collections:
- collection_type: open
  name: OptScale REST Authentication API
  slug: open-optscale-authentication-api
- collection_type: open
  name: OptScale REST Authentication Cloud Accounts API
  slug: open-optscale-cloud-accounts-api
- collection_type: open
  name: OptScale REST Authentication Employees API
  slug: open-optscale-employees-api
- collection_type: open
  name: OptScale REST Authentication Expenses API
  slug: open-optscale-expenses-api
- collection_type: open
  name: OptScale REST Authentication Optimizations API
  slug: open-optscale-optimizations-api
- collection_type: open
  name: OptScale REST Authentication Organizations API
  slug: open-optscale-organizations-api
- collection_type: open
  name: OptScale REST Authentication Pools API
  slug: open-optscale-pools-api
- collection_type: open
  name: OptScale REST Authentication Recommendations API
  slug: open-optscale-recommendations-api
- collection_type: open
  name: OptScale REST Authentication Resources API
  slug: open-optscale-resources-api
- collection_type: open
  name: OptScale REST API
  slug: open-optscale
common:
- group: commercial
  href: https://artifacts.apis.io/optscale/plans/optscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optscale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/optscale/rate-limits/optscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/optscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/optscale/finops/optscale-finops.yml
  title: ''
  type: FinOps
  url: finops/optscale-finops.yml
- group: other
  href: https://artifacts.apis.io/optscale/capabilities/optscale-capability-edges.yml
  title: OptScale Business Capability Map
  type: CapabilityMap
  url: capabilities/optscale-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/hystax/optscale/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/hystax/optscale/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/hystax/optscale/blob/integration/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/hystax/optscale/blob/integration/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/hystax/optscale/blob/integration/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/hystax/optscale/blob/integration/LICENSE
- group: agent
  href: https://artifacts.apis.io/optscale/agentic-access/optscale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optscale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/optscale/security/optscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optscale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/optscale/authentication/optscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optscale-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hystax.com/optscale/
- group: docs
  title: ''
  type: Documentation
  url: https://hystax.com/documentation/optscale/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hystax
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/hystax/optscale
- group: build
  title: ''
  type: Integrations
  url: https://hystax.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://my.optscale.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://hystax.com/feed/
created: '2026-03-27'
description: OptScale is an open-source FinOps and cloud cost optimization platform by Hystax supporting AWS, Azure, GCP, Alibaba Cloud, and Kubernetes.
finops:
- has_sources: false
  method: generated
  name: OptScale Finops
  primary_unit: request
  service_category: API
  slug: optscale-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/optscale.png
layout: provider
modified: '2026-05-19'
name: OptScale
nav: Providers
network: true
overview: 'OptScale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Cloud Accounts API, Employees API, and 6 more. Tagged areas include FinOps, Cost Optimization, Cloud, Kubernetes, and Open Source.


  The OptScale catalog on APIs.io includes 1 Spectral governance ruleset.


  OptScale''s developer surface includes authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: OptScale Plans Pricing
  plan_count: 3
  slug: optscale-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: OptScale Rate Limits
  slug: optscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: OptScale API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 1
  slug: optscale-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: base
      contribution: 6.62
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/optscale/optscale-2026-06-20T191116.png
security:
- kind: authentication
  name: OptScale Authentication
  slug: optscale-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OptScale Domain Security
  slug: optscale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: optscale
tags:
- FinOps
- Cost Optimization
- Cloud
- Kubernetes
- Open Source
website: https://hystax.com/optscale/
---

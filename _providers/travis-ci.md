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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Travis CI Agentic Access
  operation_count: 24
  slug: travis-ci-agentic-access
  summary_line: 24 operations · 12 acting
api_count: 1
apis:
- description: Current REST API used by the Travis CI web UI. 50+ resource types covering builds, jobs, repositories, users, organizations, crons, caches, environment variables, requests and config validation. Hyper
  name: Travis CI REST API v3
  slug: v3
- description: Legacy v2/v2.1 REST API; superseded by v3 but still in use. Builds, jobs, branches, logs, env vars, caches, SSH keys, requests. Authenticated via Bearer access tokens exchanged with GitHub.
  name: Travis CI REST API v2.1 (deprecated)
  slug: v2
- baseURL: https://api.travis-ci.com
  baseurl_source: declared
  description: The Builds API from Travis CI — 3 operation(s) for builds.
  name: Travis CI Builds API
  slug: travis-ci-builds-api
- baseURL: https://api.travis-ci.com
  baseurl_source: declared
  description: The Jobs API from Travis CI — 4 operation(s) for jobs.
  name: Travis CI Jobs API
  slug: travis-ci-jobs-api
- baseURL: https://api.travis-ci.com
  baseurl_source: declared
  description: The Logs API from Travis CI — 1 operation(s) for logs.
  name: Travis CI Logs API
  slug: travis-ci-logs-api
- baseURL: https://api.travis-ci.com
  baseurl_source: declared
  description: The Organizations API from Travis CI — 4 operation(s) for organizations.
  name: Travis CI Organizations API
  slug: travis-ci-organizations-api
- baseURL: https://api.travis-ci.com
  baseurl_source: declared
  description: The Repositories API from Travis CI — 6 operation(s) for repositories.
  name: Travis CI Repositories API
  slug: travis-ci-repositories-api
- baseURL: https://api.travis-ci.com
  baseurl_source: declared
  description: The Users API from Travis CI — 4 operation(s) for users.
  name: Travis CI Users API
  slug: travis-ci-users-api
artifact_total: 22
collections:
- collection_type: open
  name: Travis CI REST API v3 Builds API
  slug: open-travis-ci-builds-api
- collection_type: open
  name: Travis CI REST API v3 Builds Jobs API
  slug: open-travis-ci-jobs-api
- collection_type: open
  name: Travis CI REST API v3 Builds Logs API
  slug: open-travis-ci-logs-api
- collection_type: open
  name: Travis CI REST API v3 Builds Organizations API
  slug: open-travis-ci-organizations-api
- collection_type: open
  name: Travis CI REST API v3 Builds Repositories API
  slug: open-travis-ci-repositories-api
- collection_type: open
  name: Travis CI REST API v3 Builds Users API
  slug: open-travis-ci-users-api
- collection_type: open
  name: Travis CI REST API v3
  slug: open-travis-ci
common:
- group: other
  href: https://artifacts.apis.io/travis-ci/capabilities/travis-ci-capability-edges.yml
  title: Travis CI Business Capability Map
  type: CapabilityMap
  url: capabilities/travis-ci-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/travis-ci/agentic-access/travis-ci-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/travis-ci-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/travis-ci/security/travis-ci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travis-ci-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/travis-ci/authentication/travis-ci-authentication.yml
  title: ''
  type: Authentication
  url: authentication/travis-ci-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/travis-ci
- group: company
  title: ''
  type: Website
  url: https://www.travis-ci.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.travis-ci.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.travis-ci.com/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/travis-ci
- group: operate
  title: ''
  type: StatusPage
  url: https://www.traviscistatus.com/
- group: commercial
  href: https://artifacts.apis.io/travis-ci/plans/travis-ci-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/travis-ci-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/travis-ci/rate-limits/travis-ci-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/travis-ci-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/travis-ci/finops/travis-ci-finops.yml
  title: ''
  type: FinOps
  url: finops/travis-ci-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.travis-ci.com/feed/
created: '2026-05-08'
description: 'Travis CI is a hosted continuous integration service supporting GitHub, GitLab and Bitbucket. Two REST APIs are available: the legacy v2/v2.1 API (deprecated) and the current v3 API used by the web UI. Travis CI is also available as Enterprise (on-premises) and Server (private cloud).'
finops:
- has_sources: true
  method: generated
  name: Travis CI Finops
  primary_unit: build-credit
  service_category: DevOps / CI/CD
  slug: travis-ci-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/travis-ci.png
layout: provider
modified: '2026-05-08'
name: Travis CI
nav: Providers
network: true
overview: 'Travis CI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Builds API, Jobs API, Logs API, and 5 more. Tagged areas include DevOps, CI/CD, Builds, Open Source, and Hosted.


  The Travis CI catalog on APIs.io includes 1 Spectral governance ruleset.


  Travis CI''s developer surface includes authentication, documentation, pricing, GitHub presence, engineering blog, and 9 more developer resources.'
plans:
- name: Travis CI Plans Pricing
  plan_count: 6
  slug: travis-ci-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Travis CI Rate Limits
  slug: travis-ci-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Travis CI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: travis-ci-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/travis-ci/travis-ci-2026-06-20T195637.png
security:
- kind: authentication
  name: Travis CI Authentication
  slug: travis-ci-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Travis CI Domain Security
  slug: travis-ci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: travis-ci
tags:
- DevOps
- CI/CD
- Builds
- Open Source
- Hosted
- GitHub
website: https://www.travis-ci.com/
---

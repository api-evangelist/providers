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
- acting_count: 8
  human_in_the_loop: 0
  name: DoltHub Agentic Access
  operation_count: 18
  slug: dolthub-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- description: The open-source Dolt database ships a MySQL-compatible SQL server (dolt sql-server) over the MySQL wire protocol, giving the same versioned database hosted on DoltHub a self-hostable, drop-in SQL inte
  name: Dolt SQL Server
  slug: dolt-sql-server
- baseURL: https://www.dolthub.com/api/v1alpha1
  baseurl_source: declared
  description: The Branches API from DoltHub — 1 operation(s) for branches.
  name: DoltHub Branches API
  slug: dolthub-branches-api
- baseURL: https://www.dolthub.com/api/v1alpha1
  baseurl_source: declared
  description: The Databases API from DoltHub — 3 operation(s) for databases.
  name: DoltHub Databases API
  slug: dolthub-databases-api
- baseURL: https://www.dolthub.com/api/v1alpha1
  baseurl_source: declared
  description: The Jobs API from DoltHub — 1 operation(s) for jobs.
  name: DoltHub Jobs API
  slug: dolthub-jobs-api
- baseURL: https://www.dolthub.com/api/v1alpha1
  baseurl_source: declared
  description: The Operations API from DoltHub — 1 operation(s) for operations.
  name: DoltHub Operations API
  slug: dolthub-operations-api
- baseURL: https://www.dolthub.com/api/v1alpha1
  baseurl_source: declared
  description: The Pull Requests API from DoltHub — 3 operation(s) for pull requests.
  name: DoltHub Pull Requests API
  slug: dolthub-pull-requests-api
- baseURL: https://www.dolthub.com/api/v1alpha1
  baseurl_source: declared
  description: The SQL API from DoltHub — 4 operation(s) for sql.
  name: DoltHub SQL API
  slug: dolthub-sql-api
- baseURL: https://www.dolthub.com/api/v1alpha1
  baseurl_source: declared
  description: The Tags API from DoltHub — 1 operation(s) for tags.
  name: DoltHub Tags API
  slug: dolthub-tags-api
artifact_total: 23
collections:
- collection_type: open
  name: DoltHub Branches API
  slug: open-dolthub-branches-api
- collection_type: open
  name: DoltHub Branches Databases API
  slug: open-dolthub-databases-api
- collection_type: open
  name: DoltHub Branches Jobs API
  slug: open-dolthub-jobs-api
- collection_type: open
  name: DoltHub Branches Operations API
  slug: open-dolthub-operations-api
- collection_type: open
  name: DoltHub Branches Pull Requests API
  slug: open-dolthub-pull-requests-api
- collection_type: open
  name: DoltHub Branches SQL API
  slug: open-dolthub-sql-api
- collection_type: open
  name: DoltHub Branches Tags API
  slug: open-dolthub-tags-api
- collection_type: open
  name: DoltHub API
  slug: open-dolthub
common:
- group: agent
  href: https://artifacts.apis.io/dolthub/agentic-access/dolthub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dolthub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dolthub/security/dolthub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dolthub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dolthub/authentication/dolthub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dolthub-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dolthub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dolthub
- group: company
  title: ''
  type: Website
  url: https://www.dolthub.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dolthub.com
- group: commercial
  href: https://artifacts.apis.io/dolthub/plans/dolthub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dolthub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dolthub/rate-limits/dolthub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dolthub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dolthub/finops/dolthub-finops.yml
  title: ''
  type: FinOps
  url: finops/dolthub-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.dolthub.com/blog/rss.xml
created: '2026-06-20'
description: DoltHub is the hosting platform for Dolt, the version-controlled SQL database - "Git for data". DoltHub hosts public and private Dolt databases and exposes an HTTP API (the DoltHub SQL API) for running read and write SQL queries against any branch, plus repository, branch, tag, fork, and asynchronous job/operation management over a Git-style version-controlled MySQL-compatible database.
finops:
- has_sources: true
  method: generated
  name: DoltHub Finops
  primary_unit: ''
  service_category: Databases
  slug: dolthub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dolthub.png
layout: provider
modified: '2026-06-20'
name: DoltHub
nav: Providers
network: true
overview: 'DoltHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Branches API, Databases API, Jobs API, and 5 more. Tagged areas include Database, SQL, Version Control, Git for Data, and MySQL.


  The DoltHub catalog on APIs.io includes 1 Spectral governance ruleset.


  DoltHub''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: DoltHub Plans Pricing
  plan_count: 2
  slug: dolthub-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: DoltHub Rate Limits
  slug: dolthub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: DoltHub API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: dolthub-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 29.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.6
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.4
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/dolthub/dolthub-2026-06-20T180140.png
security:
- kind: authentication
  name: DoltHub Authentication
  slug: dolthub-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DoltHub Domain Security
  slug: dolthub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dolthub
tags:
- Database
- SQL
- Version Control
- Git for Data
- MySQL
- Developer Tools
website: https://www.dolthub.com
---

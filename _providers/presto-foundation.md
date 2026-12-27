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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Presto Foundation Agentic Access
  operation_count: 3
  slug: presto-foundation-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: The Presto Client REST API is the HTTP protocol used by Presto clients to submit SQL queries to a Presto coordinator and stream back results. It centers on POST /v1/statement to submit a query, GET on
  name: Presto Client REST API
  slug: presto-client-rest-api
- description: The Presto Coordinator REST API exposes resources for inspecting and managing a running Presto cluster, including Node, Query, Stage, Statement, and Task resources. These endpoints are served by the c
  name: Presto Coordinator REST API
  slug: presto-coordinator-rest-api
- baseURL_template: http://{coordinator}:{port}
  baseurl_source: spec_template
  description: Submit, page, and cancel SQL queries.
  name: Presto Foundation Statement API
  slug: presto-foundation-statement-api
artifact_total: 13
collections:
- collection_type: open
  name: Presto Client REST Statement API
  slug: open-presto-foundation-statement-api
- collection_type: open
  name: Presto Client REST API
  slug: open-presto-foundation
common:
- group: commercial
  href: https://artifacts.apis.io/presto-foundation/plans/presto-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/presto-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/presto-foundation/rate-limits/presto-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/presto-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/presto-foundation/finops/presto-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/presto-foundation-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.prestodb.io/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/prestodb/presto/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/prestodb/presto/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/prestodb/presto/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/prestodb/presto/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/prestodb/presto/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/presto-foundation/agentic-access/presto-foundation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/presto-foundation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/presto-foundation/security/presto-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presto-foundation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/presto-foundation/authentication/presto-foundation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/presto-foundation-authentication.yml
- group: auth
  href: https://artifacts.apis.io/presto-foundation/scopes/presto-foundation-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/presto-foundation-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/presto-foundation
- group: start
  title: ''
  type: Portal
  url: https://prestodb.io/
- group: docs
  title: ''
  type: Documentation
  url: https://prestodb.io/docs/current/
- group: other
  title: ''
  type: Foundation
  url: https://prestodb.io/foundation/
- group: company
  title: ''
  type: Blog
  url: https://prestodb.io/blog/
- group: operate
  title: ''
  type: Community
  url: https://prestodb.io/community/
- group: other
  title: ''
  type: Events
  url: https://prestodb.io/events/
- group: other
  title: ''
  type: Resources
  url: https://prestodb.io/resources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prestodb
- group: operate
  title: ''
  type: Slack
  url: https://communityinviter.com/apps/prestodb/prestodb
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/prestodb
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/PrestoDB
- group: other
  title: ''
  type: Linux Foundation
  url: https://www.linuxfoundation.org/projects/case-studies/presto/
- group: commercial
  href: https://artifacts.apis.io/presto-foundation/terms/presto-foundation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/presto-foundation-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/presto-foundation/data-license/presto-foundation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/presto-foundation-data-license.yml
created: '2026-03-16'
description: The Presto Foundation is a Linux Foundation project supporting Presto, an open source distributed SQL query engine for big data analytics. Founded by Facebook (Meta), Uber, Twitter, and Alibaba, Presto enables interactive analytics across diverse data sources at massive scale, with a vendor-neutral governance model and an active ecosystem of contributors and integrations.
finops:
- has_sources: false
  method: generated
  name: Presto Foundation Finops
  primary_unit: request
  service_category: API
  slug: presto-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/presto-foundation.png
layout: provider
modified: '2026-04-28'
name: Presto Foundation
nav: Providers
network: true
overview: 'Presto Foundation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Statement API, and 2 more. Tagged areas include Analytics, Big Data, Distributed SQL, Linux Foundation, and Open Source.


  The Presto Foundation catalog on APIs.io includes 1 Spectral governance ruleset.


  Presto Foundation''s developer surface includes authentication, developer portal, documentation, engineering blog, YouTube channel, and 23 more developer resources.'
plans:
- name: Presto Foundation Plans Pricing
  plan_count: 3
  slug: presto-foundation-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Presto Foundation Rate Limits
  slug: presto-foundation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Presto Foundation API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: presto-foundation-rules
scopes:
- name: Presto Foundation Scopes
  scope_count: 0
  slug: presto-foundation-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: base
      contribution: 3.22
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 48.2
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/presto-foundation/presto-foundation-2026-06-20T192054.png
security:
- kind: authentication
  name: Presto Foundation Authentication
  slug: presto-foundation-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Presto Foundation Domain Security
  slug: presto-foundation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: presto-foundation
tags:
- Analytics
- Big Data
- Distributed SQL
- Linux Foundation
- Open Source
- Query Engine
- SQL
website: https://www.prestodb.io/
---

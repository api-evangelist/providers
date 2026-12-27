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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: MySQL Agentic Access
  operation_count: 4
  slug: mysql-agentic-access
  summary_line: 4 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The MySQL REST Service (MRS) provides a RESTful interface for accessing MySQL databases. Endpoints are dynamically defined per database schema and table by the database administrator.
  name: MySQL REST Service
  slug: mysql-rest-service
- description: Modern API for MySQL with CRUD operations and NoSQL document store capabilities, available across multiple language connectors.
  name: MySQL X DevAPI
  slug: x-devapi
- description: Native driver APIs for connecting applications to MySQL across multiple programming languages including Python, Node.js, Java, and .NET.
  name: MySQL Connector APIs
  slug: connectors
- baseURL_template: https://localhost:8443/{serviceName}
  baseurl_source: spec_template
  description: MRS authentication endpoints (SCRAM and OAuth2).
  name: MySQL Authentication API
  phrasing_intents:
  - id: mrsLogin
    intent: Log in to MySQL REST Service with SCRAM
    question: How do I authenticate against MySQL REST Service using SCRAM?
  - id: oauthLogin
    intent: Start an OAuth2 login flow
    question: How do I log in to MySQL REST Service with my Google or Facebook account?
  - id: mrsLogout
    intent: Log out of MySQL REST Service
    question: How do I end my current session on MySQL REST Service?
  - id: mrsAuthStatus
    intent: Check my current authentication session
    question: Is my session on MySQL REST Service still valid?
  phrasing_ops: 4
  slug: mysql-authentication-api
artifact_total: 13
collections:
- collection_type: open
  name: MySQL REST Service (MRS) Runtime Authentication API
  slug: open-mysql-authentication-api
- collection_type: open
  name: MySQL REST Service (MRS) Runtime API
  slug: open-mysql
common:
- group: commercial
  href: https://artifacts.apis.io/mysql/plans/mysql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mysql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mysql/rate-limits/mysql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mysql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mysql/finops/mysql-finops.yml
  title: ''
  type: FinOps
  url: finops/mysql-finops.yml
- group: company
  title: ''
  type: Website
  url: https://mysql.com
- group: agent
  href: https://artifacts.apis.io/mysql/agentic-access/mysql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mysql-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mysql/security/mysql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mysql-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mysql/authentication/mysql-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mysql-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.mysql.com/doc/mysql-getting-started/en/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.mysql.com/doc/
- group: other
  title: ''
  type: Downloads
  url: https://dev.mysql.com/downloads/
- group: operate
  title: ''
  type: Community
  url: https://www.mysql.com/community/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/mysql/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mysql
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/mysql
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mysql.com/about/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
created: '2024-01-01'
description: MySQL is the world's most popular open-source relational database management system. This index covers the developer-facing APIs and interfaces for MySQL, including the MySQL REST Service, X DevAPI, and native connectors.
finops:
- has_sources: false
  method: generated
  name: MySQL Finops
  primary_unit: request
  service_category: API
  slug: mysql-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mysql.png
layout: provider
modified: '2026-09-16'
name: MySQL
nav: Providers
network: true
overview: 'MySQL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, and 3 more. Tagged areas include Database, Open Source, RDBMS, Relational Database, and SQL.


  The MySQL catalog on APIs.io includes 1 Spectral governance ruleset.


  MySQL''s developer surface includes authentication, getting-started guide, documentation, engineering blog, Stack Overflow tag, and 11 more developer resources.'
plans:
- name: MySQL Plans Pricing
  plan_count: 3
  slug: mysql-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: MySQL Rate Limits
  slug: mysql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: MySQL API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: mysql-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 41.3
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 30.9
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
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mysql/mysql-2026-06-20T185918.png
security:
- kind: authentication
  name: MySQL Authentication
  slug: mysql-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: MySQL Domain Security
  slug: mysql-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mysql
tags:
- Database
- Open Source
- RDBMS
- Relational Database
- SQL
website: https://mysql.com
---

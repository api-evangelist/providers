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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Teable Agentic Access
  operation_count: 34
  slug: teable-agentic-access
  summary_line: 34 operations · 20 acting
api_count: 1
apis:
- baseURL: https://app.teable.io/api
  baseurl_source: declared
  description: File attachments.
  name: Teable Attachment API
  slug: teable-attachment-api
- baseURL: https://app.teable.io/api
  baseurl_source: declared
  description: Postgres-backed databases within a space.
  name: Teable Base API
  slug: teable-base-api
- baseURL: https://app.teable.io/api
  baseurl_source: declared
  description: Columns within a table.
  name: Teable Field API
  slug: teable-field-api
- baseURL: https://app.teable.io/api
  baseurl_source: declared
  description: Rows within a table.
  name: Teable Record API
  slug: teable-record-api
- baseURL: https://app.teable.io/api
  baseurl_source: declared
  description: Top-level workspaces.
  name: Teable Space API
  slug: teable-space-api
- baseURL: https://app.teable.io/api
  baseurl_source: declared
  description: Spreadsheet-like tables within a base.
  name: Teable Table API
  slug: teable-table-api
- baseURL: https://app.teable.io/api
  baseurl_source: declared
  description: Views over a table.
  name: Teable View API
  slug: teable-view-api
artifact_total: 22
collections:
- collection_type: open
  name: Teable Attachment API
  slug: open-teable-attachment-api
- collection_type: open
  name: Teable Attachment Base API
  slug: open-teable-base-api
- collection_type: open
  name: Teable Attachment Field API
  slug: open-teable-field-api
- collection_type: open
  name: Teable Attachment Record API
  slug: open-teable-record-api
- collection_type: open
  name: Teable Attachment Space API
  slug: open-teable-space-api
- collection_type: open
  name: Teable Attachment Table API
  slug: open-teable-table-api
- collection_type: open
  name: Teable Attachment View API
  slug: open-teable-view-api
- collection_type: open
  name: Teable API
  slug: open-teable
common:
- group: agent
  href: https://artifacts.apis.io/teable/agentic-access/teable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teable/security/teable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/teable/authentication/teable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teable-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teableio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teable
- group: company
  title: ''
  type: Website
  url: https://teable.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.teable.ai/en/api-doc/overview
- group: commercial
  href: https://artifacts.apis.io/teable/plans/teable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teable/rate-limits/teable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teable/finops/teable-finops.yml
  title: ''
  type: FinOps
  url: finops/teable-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://teable.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teableio/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teableio/teable-mcp
created: '2026-06-20'
description: Teable is an open-source, no-code database platform built on PostgreSQL and positioned as an Airtable alternative. It pairs a spreadsheet-style UI with a documented REST API for managing spaces, bases, tables, fields, records, views, and attachments, scaling to millions of rows while keeping data in a real Postgres database.
finops:
- has_sources: true
  method: generated
  name: Teable Finops
  primary_unit: ''
  service_category: Databases and Productivity
  slug: teable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teable.png
layout: provider
modified: '2026-06-20'
name: Teable
nav: Providers
network: true
overview: 'Teable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Attachment API, Base API, Field API, and 4 more. Tagged areas include No-Code, Database, Airtable Alternative, PostgreSQL, and Open Source.


  The Teable catalog on APIs.io includes 1 Spectral governance ruleset.


  Teable''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Teable Plans Pricing
  plan_count: 5
  slug: teable-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Teable Rate Limits
  slug: teable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Teable API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: teable-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.2
    developer_ergonomics: 30.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.6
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
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/teable/teable-2026-06-20T194954.png
security:
- kind: authentication
  name: Teable Authentication
  slug: teable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Teable Domain Security
  slug: teable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teable
tags:
- No-Code
- Database
- Airtable Alternative
- PostgreSQL
- Open Source
website: https://teable.io
---

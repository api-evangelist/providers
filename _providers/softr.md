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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Softr Agentic Access
  operation_count: 14
  slug: softr-agentic-access
  summary_line: 14 operations · 10 acting
api_count: 1
apis:
- description: 'Softr Workflows fire outbound automations and HTTP webhook calls in response to app events (such as record or user changes), letting external systems react to activity inside a Softr app. There is no '
  name: Softr Webhooks and Workflows
  slug: webhooks
- baseURL: https://studio-api.softr.io/v1/api
  baseurl_source: declared
  description: List and manage Softr Databases.
  name: Softr Databases API
  slug: softr-databases-api
- baseURL: https://studio-api.softr.io/v1/api
  baseurl_source: declared
  description: Create, read, update, delete, and search records.
  name: Softr Records API
  slug: softr-records-api
- baseURL: https://studio-api.softr.io/v1/api
  baseurl_source: declared
  description: Manage end users of a published Softr app.
  name: Softr Users API
  slug: softr-users-api
artifact_total: 16
collections:
- collection_type: open
  name: Softr Databases API
  slug: open-softr-databases-api
- collection_type: open
  name: Softr Databases Records API
  slug: open-softr-records-api
- collection_type: open
  name: Softr Databases Users API
  slug: open-softr-users-api
- collection_type: open
  name: Softr API
  slug: open-softr
common:
- group: agent
  href: https://artifacts.apis.io/softr/agentic-access/softr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/softr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/softr/security/softr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/softr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/softr/authentication/softr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/softr-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/softr-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/softr
- group: company
  title: ''
  type: Website
  url: https://www.softr.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.softr.io
- group: commercial
  href: https://artifacts.apis.io/softr/plans/softr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/softr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/softr/rate-limits/softr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/softr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/softr/finops/softr-finops.yml
  title: ''
  type: FinOps
  url: finops/softr-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.softr.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/softr-io/softr-io-skills
created: '2026-06-20'
description: Softr is a no-code platform for building client portals, internal tools, and web apps on top of Airtable, Google Sheets, and the native Softr Database. Its public REST APIs let you manage app users (create, invite, activate, magic links) and read and write records in Softr Databases programmatically using a Softr-Api-Key header.
finops:
- has_sources: true
  method: generated
  name: Softr Finops
  primary_unit: ''
  service_category: Developer Tools and No-Code Platforms
  slug: softr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/softr.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.softr.io over HTTP.
  name: Softr MCP Server
  slug: softr
modified: '2026-06-20'
name: Softr
nav: Providers
network: true
overview: 'Softr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Databases API, Records API, Users API, and 1 more. Tagged areas include No-Code, App Builder, Client Portals, User Management, and Database.


  The Softr catalog on APIs.io includes 1 Spectral governance ruleset.


  Softr''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Softr Plans Pricing
  plan_count: 5
  slug: softr-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 6
  name: Softr Rate Limits
  slug: softr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Softr API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: softr-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.5
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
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
screenshot: https://apis.io/screenshots/softr/softr-2026-06-20T194132.png
security:
- kind: authentication
  name: Softr Authentication
  slug: softr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Softr Domain Security
  slug: softr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: softr
tags:
- No-Code
- App Builder
- Client Portals
- User Management
- Database
website: https://www.softr.io
---

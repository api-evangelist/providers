---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Folk Agentic Access
  operation_count: 39
  slug: folk-agentic-access
  summary_line: 39 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to companies.
  name: Folk Companies API
  slug: folk-companies-api
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to deals.
  name: Folk Deals API
  slug: folk-deals-api
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to groups.
  name: Folk Groups API
  slug: folk-groups-api
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to interactions.
  name: Folk Interactions API
  slug: folk-interactions-api
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to notes.
  name: Folk Notes API
  slug: folk-notes-api
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to people.
  name: Folk People API
  slug: folk-people-api
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to reminders.
  name: Folk Reminders API
  slug: folk-reminders-api
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to users.
  name: Folk Users API
  slug: folk-users-api
- baseURL: https://api.folk.app
  baseurl_source: declared
  description: Operations related to webhooks.
  name: Folk Webhooks API
  slug: folk-webhooks-api
artifact_total: 30
collections:
- collection_type: open
  name: Folk External API
  slug: open-folk-app
- collection_type: open
  name: Folk External Companies API
  slug: open-folk-companies-api
- collection_type: open
  name: Folk External Companies Deals API
  slug: open-folk-deals-api
- collection_type: open
  name: Folk External Companies Groups API
  slug: open-folk-groups-api
- collection_type: open
  name: Folk External Companies Interactions API
  slug: open-folk-interactions-api
- collection_type: open
  name: Folk External Companies Notes API
  slug: open-folk-notes-api
- collection_type: open
  name: Folk External Companies People API
  slug: open-folk-people-api
- collection_type: open
  name: Folk External Companies Reminders API
  slug: open-folk-reminders-api
- collection_type: open
  name: Folk External Companies Users API
  slug: open-folk-users-api
- collection_type: open
  name: Folk External Companies Webhooks API
  slug: open-folk-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/folk/capabilities/folk-capability-edges.yml
  title: Folk Business Capability Map
  type: CapabilityMap
  url: capabilities/folk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/folk/agentic-access/folk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/folk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/folk/security/folk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/folk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/folk/authentication/folk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/folk-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.folk.app/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.folk.app/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/folk-js
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/folkhq/
- group: company
  title: ''
  type: Blog
  url: https://www.folk.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.folk.app/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.folk.app/
- group: other
  title: ''
  type: X
  url: https://twitter.com/FolkHQ
- group: design
  href: https://artifacts.apis.io/folk/vocabulary/folk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/folk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/folk/json-ld/folk-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/folk-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/folk/plans/folk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/folk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/folk/rate-limits/folk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/folk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/folk/finops/folk-finops.yml
  title: ''
  type: FinOps
  url: finops/folk-finops.yml
created: '2026-06-12'
description: Folk is a collaborative CRM platform designed for agencies, investors, and sales teams who need to manage relationships at scale. It provides a REST API organized around predictable resource-oriented URLs, accepting and returning JSON-encoded payloads with standard HTTP response codes. The API enables developers to manage contacts (people and companies), pipelines and deals, notes, reminders, interactions, and custom fields programmatically. Webhooks are supported for real-time event notifications, and the platform integrates with 5,000+ tools including Gmail, Outlook, LinkedIn, WhatsApp, and Zapier. API access is available on the Premium and Enterprise plans.
examples:
- key_count: 1
  name: Folk Examples
  slug: folk-examples
finops:
- has_sources: false
  method: generated
  name: Folk Finops
  primary_unit: ''
  service_category: CRM / Contact Management
  slug: folk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/folk.png
json_schemas:
- name: Folk API Schemas
  property_count: 0
  slug: folk-schemas
jsonld:
- class_count: 28
  name: Folk Context
  property_count: 26
  slug: folk-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.folk.app over HTTP.
  name: Folk MCP Server
  slug: folk
modified: '2026-06-12'
name: Folk
nav: Providers
network: true
overview: 'Folk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Companies API, Deals API, Groups API, and 6 more. Tagged areas include CRM, Contacts, Pipelines, Sales, and Relationships.


  The Folk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Folk''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Folk Plans Pricing
  plan_count: 3
  slug: folk-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Folk Rate Limits
  slug: folk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Folk — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: folk-jsonschema-spectral-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 76.1
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/folk/folk-2026-07-25T214908.png
security:
- kind: authentication
  name: Folk Authentication
  slug: folk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Folk Domain Security
  slug: folk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: folk
tags:
- CRM
- Contacts
- Pipelines
- Sales
- Relationships
- Notes
- Deals
- Webhook
website: https://www.folk.app/
---

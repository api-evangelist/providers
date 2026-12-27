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
- acting_count: 14
  human_in_the_loop: 0
  name: NodePing Agentic Access
  operation_count: 25
  slug: nodeping-agentic-access
  summary_line: 25 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.nodeping.com/api/1
  baseurl_source: declared
  description: The Accounts API from NodePing — 1 operation(s) for accounts.
  name: NodePing Accounts API
  slug: nodeping-accounts-api
- baseURL: https://api.nodeping.com/api/1
  baseurl_source: declared
  description: The Checks API from NodePing — 2 operation(s) for checks.
  name: NodePing Checks API
  slug: nodeping-checks-api
- baseURL: https://api.nodeping.com/api/1
  baseurl_source: declared
  description: The Contacts API from NodePing — 1 operation(s) for contacts.
  name: NodePing Contacts API
  slug: nodeping-contacts-api
- baseURL: https://api.nodeping.com/api/1
  baseurl_source: declared
  description: The Info API from NodePing — 1 operation(s) for info.
  name: NodePing Info API
  slug: nodeping-info-api
- baseURL: https://api.nodeping.com/api/1
  baseurl_source: declared
  description: The Notifications API from NodePing — 1 operation(s) for notifications.
  name: NodePing Notifications API
  slug: nodeping-notifications-api
- baseURL: https://api.nodeping.com/api/1
  baseurl_source: declared
  description: The Results API from NodePing — 3 operation(s) for results.
  name: NodePing Results API
  slug: nodeping-results-api
- baseURL: https://api.nodeping.com/api/1
  baseurl_source: declared
  description: The Schedules API from NodePing — 1 operation(s) for schedules.
  name: NodePing Schedules API
  slug: nodeping-schedules-api
- baseURL: https://api.nodeping.com/api/1
  baseurl_source: declared
  description: The Contact Groups API from NodePing — 1 operation(s) for contact groups.
  name: NodePing Contact Groups API
  slug: nodeping-contact-groups-api
artifact_total: 26
collections:
- collection_type: open
  name: NodePing Accounts API
  slug: open-nodeping-accounts-api
- collection_type: open
  name: NodePing Accounts Checks API
  slug: open-nodeping-checks-api
- collection_type: open
  name: NodePing Accounts Contactgroups API
  slug: open-nodeping-contactgroups-api
- collection_type: open
  name: NodePing Accounts Contacts API
  slug: open-nodeping-contacts-api
- collection_type: open
  name: NodePing Accounts Info API
  slug: open-nodeping-info-api
- collection_type: open
  name: NodePing Accounts Notifications API
  slug: open-nodeping-notifications-api
- collection_type: open
  name: NodePing Accounts Results API
  slug: open-nodeping-results-api
- collection_type: open
  name: NodePing Accounts Schedules API
  slug: open-nodeping-schedules-api
- collection_type: open
  name: NodePing API
  slug: open-nodeping
common:
- group: commercial
  href: https://artifacts.apis.io/nodeping/plans/nodeping-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodeping-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nodeping/rate-limits/nodeping-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nodeping-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nodeping/finops/nodeping-finops.yml
  title: ''
  type: FinOps
  url: finops/nodeping-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.nodeping.com/feed/
- group: other
  href: https://artifacts.apis.io/nodeping/capabilities/nodeping-capability-edges.yml
  title: NodePing Business Capability Map
  type: CapabilityMap
  url: capabilities/nodeping-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nodeping/agentic-access/nodeping-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nodeping-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nodeping/security/nodeping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodeping-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nodeping/authentication/nodeping-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nodeping-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NodePing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nodeping
- group: company
  title: ''
  type: Website
  url: https://nodeping.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nodeping.com/docs-api.html
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/nodeping/refs/heads/main/openapi/nodeping-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/nodeping/refs/heads/main/json-schema/nodeping-check-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/nodeping/refs/heads/main/json-ld/nodeping-context.jsonld
created: '2025-02-12'
description: NodePing provides uptime monitoring for websites and services with flat-rate plans that include unlimited international SMS notifications and unlimited users. The REST API exposes accounts, contacts, contact groups, schedules, checks, results, notifications, and probe info.
finops:
- has_sources: false
  method: generated
  name: NodePing Finops
  primary_unit: request
  service_category: API
  slug: nodeping-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nodeping.png
json_schemas:
- name: NodePing Check
  property_count: 21
  slug: nodeping-check
jsonld:
- class_count: 13
  name: Nodeping Context
  property_count: 0
  slug: nodeping-context
layout: provider
modified: '2026-10-06'
name: NodePing
nav: Providers
network: true
overview: 'NodePing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Checks API, Contacts API, and 5 more. Tagged areas include Monitoring, Uptime, Notification, and Software-as-a-Service.


  The NodePing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NodePing''s developer surface includes authentication, documentation, and 13 more developer resources.'
plans:
- name: NodePing Plans Pricing
  plan_count: 3
  slug: nodeping-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: NodePing Rate Limits
  slug: nodeping-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NodePing — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: nodeping-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.5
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
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.53
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 63.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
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
screenshot: https://apis.io/screenshots/nodeping/nodeping-2026-06-20T190350.png
security:
- kind: authentication
  name: NodePing Authentication
  slug: nodeping-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NodePing Domain Security
  slug: nodeping-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nodeping
tags:
- Monitoring
- Uptime
- Notification
- Software-as-a-Service
website: https://nodeping.com/
---

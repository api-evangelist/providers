---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Xometry Agentic Access
  operation_count: 29
  slug: xometry-agentic-access
  summary_line: 29 operations · 9 acting
api_count: 3
apis:
- baseURL: https://api.developer.xometry.com
  baseurl_source: declared
  description: Xometry's manufacturing API providing jobs, offers, and webhooks.
  name: Xometry API
  slug: xometry-api
- baseURL: https://api.developer.xometry.com
  baseurl_source: declared
  description: Jobs Media has multiple types
  name: Xometry Job Media API
  slug: xometry-job-media-api
- baseURL: https://api.developer.xometry.com
  baseurl_source: declared
  description: The Line Items API from Xometry, for line items.
  name: Xometry Line Items API
  slug: xometry-line-items-api
- baseURL: https://api.developer.xometry.com
  baseurl_source: declared
  description: Offer Media has multiple types
  name: Xometry Offer Media API
  slug: xometry-offer-media-api
- baseURL: https://api.developer.xometry.com
  baseurl_source: declared
  description: Offers
  name: Xometry Offers API
  slug: xometry-offers-api
- baseURL: https://api.developer.xometry.com/
  baseurl_source: declared
  description: The Webhook Events API from Xometry, for webhook events.
  name: Xometry Webhook Events API
  slug: xometry-webhook-events-api
- baseURL: https://api.developer.xometry.com/
  baseurl_source: declared
  description: The Webhooks API from Xometry, for webhooks.
  name: Xometry Webhooks API
  slug: xometry-webhooks-api
artifact_total: 19
asyncapis:
- description: ''
  name: Xometry Webhooks
  slug: xometry-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/xometry/agentic-access/xometry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xometry-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/xometry/rate-limits/xometry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xometry-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/xometry/rules/xometry-rules.yml
  title: ''
  type: Spectral
  url: rules/xometry-rules.yml
- group: design
  href: https://artifacts.apis.io/xometry/json-ld/xometry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xometry-context.jsonld
- group: design
  href: https://artifacts.apis.io/xometry/vocabulary/xometry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xometry-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xometry/asyncapi/xometry-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xometry-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xometry/data-model/xometry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xometry-data-model.yml
- group: operate
  href: https://artifacts.apis.io/xometry/changelog/xometry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xometry-changelog.yml
- group: auth
  href: https://artifacts.apis.io/xometry/authentication/xometry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xometry-authentication.yml
- group: design
  href: https://artifacts.apis.io/xometry/conformance/xometry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xometry-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xometry/llms/xometry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xometry-llms.txt
- group: other
  href: https://artifacts.apis.io/xometry/hosts/xometry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xometry-hosts.yml
- group: other
  href: https://artifacts.apis.io/xometry/vendors/xometry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xometry-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.xometry.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xometry.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.xometry.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.xometry.com/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.xometry.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.xometry.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.xometry.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xometry
- group: auth
  href: https://artifacts.apis.io/xometry/security/xometry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xometry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xometry.com
created: '2026-12-17'
description: Xometry operates an online platform that connects buyers with a network of manufacturers to produce custom parts and prototypes. It offers services including CNC machining, additive manufacturing (3D printing), sheet and tube fabrication, injection molding, and high‑volume metal production for industries such as aerospace, automotive, electronics, and medical. Users upload design files to receive instant quotes and order parts without minimum volume requirements.
image: https://images.prismic.io/xometry-marketing/06058e13-27c3-46eb-b29d-d250b7f926dc_xometry-logo.png?auto=compress,format
json_schemas:
- name: AdvanceLineItemStatusPayload
  property_count: 1
  slug: xometry-advance-line-item-status-payload
- name: AdvanceMilestonePayload
  property_count: 1
  slug: xometry-advance-milestone-payload
- name: JobResponse
  property_count: 1
  slug: xometry-job-response
- name: JobsResponse
  property_count: 1
  slug: xometry-jobs-response
- name: UpdateJobPayloadSchema
  property_count: 1
  slug: xometry-update-job-payload-schema
jsonld:
- class_count: 26
  name: Xometry Context
  property_count: 36
  slug: xometry-context
layout: provider
modified: '2026-12-17'
name: Xometry
nav: Providers
network: true
overview: 'Xometry publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Job Media API, Line Items API, and 5 more. Tagged areas include Manufacturing, CNC Machining, 3D Printing, Injection Molding, and Supply Chain.


  The Xometry catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Xometry''s developer surface includes changelog, authentication, support, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 2
  name: Xometry Rate Limits
  slug: xometry-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Xometry API Rules
  rule_count: 44
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 7
  slug: xometry-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.42
  coverage:
    artifact_dirs: 21
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 39.5
    discoverability: 80.4
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Xometry Authentication
  slug: xometry-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Xometry Domain Security
  slug: xometry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xometry
tags:
- Manufacturing
- CNC Machining
- 3D Printing
- Injection Molding
- Supply Chain
- Digital Marketplace
- Prototyping
- Production Parts
website: https://xometry.com
---

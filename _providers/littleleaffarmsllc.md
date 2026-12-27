---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    error_semantics: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Little Leaf Farms Agentic Access
  operation_count: 13
  slug: littleleaffarmsllc-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.littleleaffarms.com
  baseurl_source: declared
  description: The health API from Little Leaf Farms, for health.
  name: Little Leaf Farms Health API
  slug: littleleaffarmsllc-health-api
- baseURL: https://api.littleleaffarms.com
  baseurl_source: declared
  description: The log API from Little Leaf Farms, for log.
  name: Little Leaf Farms Log API
  slug: littleleaffarmsllc-log-api
- baseURL: https://api.littleleaffarms.com
  baseurl_source: declared
  description: The lu API from Little Leaf Farms, for lu.
  name: Little Leaf Farms Lu API
  slug: littleleaffarmsllc-lu-api
- baseURL: https://api.littleleaffarms.com
  baseurl_source: declared
  description: The notification API from Little Leaf Farms, for notification.
  name: Little Leaf Farms Notification API
  slug: littleleaffarmsllc-notification-api
- baseURL: https://api.littleleaffarms.com
  baseurl_source: declared
  description: The review API from Little Leaf Farms, for review.
  name: Little Leaf Farms Review API
  slug: littleleaffarmsllc-review-api
- baseURL: https://api.littleleaffarms.com
  baseurl_source: declared
  description: The version API from Little Leaf Farms, for version.
  name: Little Leaf Farms Version API
  slug: littleleaffarmsllc-version-api
- baseURL: https://api.littleleaffarms.com
  baseurl_source: declared
  description: The view API from Little Leaf Farms, for view.
  name: Little Leaf Farms View API
  slug: littleleaffarmsllc-view-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/littleleaffarmsllc/agentic-access/littleleaffarmsllc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/littleleaffarmsllc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/littleleaffarmsllc/rules/littleleaffarmsllc-rules.yml
  title: ''
  type: Spectral
  url: rules/littleleaffarmsllc-rules.yml
- group: design
  href: https://artifacts.apis.io/littleleaffarmsllc/json-ld/littleleaffarmsllc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/littleleaffarmsllc-context.jsonld
- group: design
  href: https://artifacts.apis.io/littleleaffarmsllc/vocabulary/littleleaffarmsllc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/littleleaffarmsllc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/littleleaffarmsllc/data-model/littleleaffarmsllc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/littleleaffarmsllc-data-model.yml
- group: design
  href: https://artifacts.apis.io/littleleaffarmsllc/errors/littleleaffarmsllc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/littleleaffarmsllc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/littleleaffarmsllc/conformance/littleleaffarmsllc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/littleleaffarmsllc-conformance.yml
- group: other
  href: https://artifacts.apis.io/littleleaffarmsllc/hosts/littleleaffarmsllc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/littleleaffarmsllc-hosts.yml
- group: other
  href: https://artifacts.apis.io/littleleaffarmsllc/vendors/littleleaffarmsllc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/littleleaffarmsllc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://littleleaffarms.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://littleleaffarms.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://littleleaffarms.com/news/
- group: auth
  href: https://artifacts.apis.io/littleleaffarmsllc/authentication/littleleaffarmsllc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/littleleaffarmsllc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/littleleaffarmsllc/security/littleleaffarmsllc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/littleleaffarmsllc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://littleleaffarms.com
created: '2026-12-15'
description: 'Littleleaffarmsllc is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://littleleaffarms.com/wp-content/uploads/2026/09/LLF_Logo-scaled.png
json_schemas:
- name: DeviceRegistration
  property_count: 3
  slug: littleleaffarmsllc-device-registration
- name: MarkReadRequest
  property_count: 1
  slug: littleleaffarmsllc-mark-read-request
- name: NotificationRequest
  property_count: 6
  slug: littleleaffarmsllc-notification-request
- name: Notification
  property_count: 7
  slug: littleleaffarmsllc-notification
- name: ProductionStatus
  property_count: 12
  slug: littleleaffarmsllc-production-status
- name: Version
  property_count: 2
  slug: littleleaffarmsllc-version
jsonld:
- class_count: 10
  name: Littleleaffarmsllc Context
  property_count: 32
  slug: littleleaffarmsllc-context
layout: provider
modified: '2026-12-15'
name: Little Leaf Farms
nav: Providers
network: true
overview: 'Little Leaf Farms publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Health API, Log API, Lu API, and 4 more. Tagged areas include Lettuce, Baby Greens, Salad Kits, Greenhouse, and Grocery.


  The Little Leaf Farms catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Little Leaf Farms'' developer surface includes authentication and 14 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Little Leaf Farms API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 2
  slug: littleleaffarmsllc-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/littleleaffarmsllc/littleleaffarmsllc-2026-12-08T224943.png
security:
- kind: authentication
  name: Little Leaf Farms Authentication
  slug: littleleaffarmsllc-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Little Leaf Farms Domain Security
  slug: littleleaffarmsllc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: littleleaffarmsllc
tags:
- Lettuce
- Baby Greens
- Salad Kits
- Greenhouse
- Grocery
- Food Service
website: https://littleleaffarms.com
---

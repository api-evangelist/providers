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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 22.0
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://connect.modernis.com
  baseurl_source: declared
  description: Franchise dashboards and dashboard types
  name: Modern Dashboards API
  slug: modern-dashboards-api
- baseURL: https://connect.modernis.com
  baseurl_source: declared
  description: Work-order event types and event creation
  name: Modern Events API
  slug: modern-events-api
- baseURL: https://connect.modernis.com
  baseurl_source: declared
  description: Token exchange / authentication
  name: Modern Federation API
  slug: modern-federation-api
- baseURL: https://connect.modernis.com
  baseurl_source: declared
  description: Technician / work-order notes
  name: Modern Notes API
  slug: modern-notes-api
- baseURL: https://connect.modernis.com
  baseurl_source: declared
  description: Customer notifications
  name: Modern Notifications API
  slug: modern-notifications-api
- baseURL: https://connect.modernis.com
  baseurl_source: declared
  description: Technician records
  name: Modern Technicians API
  slug: modern-technicians-api
- baseURL: https://connect.modernis.com
  baseurl_source: declared
  description: Dashboard users
  name: Modern Users API
  slug: modern-users-api
- baseURL: https://connect.modernis.com
  baseurl_source: declared
  description: Service work order lifecycle
  name: Modern Work Orders API
  slug: modern-work-orders-api
artifact_total: 22
collections:
- collection_type: postman
  name: MODERN Partner API - Documentation
  slug: postman-modern-partner-api
- collection_type: open
  name: MODERN Partner Dashboards API
  slug: open-modern-dashboards-api
- collection_type: open
  name: MODERN Partner Dashboards Events API
  slug: open-modern-events-api
- collection_type: open
  name: MODERN Partner Dashboards Federation API
  slug: open-modern-federation-api
- collection_type: open
  name: MODERN Partner Dashboards Notes API
  slug: open-modern-notes-api
- collection_type: open
  name: MODERN Partner Dashboards Notifications API
  slug: open-modern-notifications-api
- collection_type: open
  name: MODERN Partner Dashboards Technicians API
  slug: open-modern-technicians-api
- collection_type: open
  name: MODERN Partner Dashboards Users API
  slug: open-modern-users-api
- collection_type: open
  name: MODERN Partner Dashboards Work Orders API
  slug: open-modern-work-orders-api
common:
- group: company
  title: ''
  type: Blog
  url: https://modernis.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://modernis.com/feed/
- group: agent
  href: https://artifacts.apis.io/modern/mcp/modern-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/modern-mcp.yml
- group: other
  href: https://artifacts.apis.io/modern/overlays/modern-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modern-partner-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/modern/security/modern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modern-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modernis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.modernis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.modernis.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.modernis.com/
- group: auth
  href: https://artifacts.apis.io/modern/authentication/modern-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modern-authentication.yml
- group: start
  title: ''
  type: Login
  url: https://service.modernis.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modernis.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/modern/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/modern/privacy/modern-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modern-privacy-policy.yml
created: '2026-07-17'
description: Modern (modernis.com) is a two-way customer interaction platform for heavy-equipment dealerships, unifying service communications "from intake to invoice" across construction, agriculture, mining, landscaping, and material-handling sectors. It provides two-way text and email messaging, digital repair-order approvals, inspection and warranty documentation, outbound maintenance scheduling, rental tracking, parts-order status, and DMS integration. The MODERN Partner API (docs.modernis.com, base https://connect.modernis.com) lets authorized integrators read dealership dashboards, manage service work orders, post work-order events, send customer notifications, and maintain technicians and notes on a franchise's behalf using 24-hour bearer tokens exchanged from franchise credentials.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/modern.png
layout: provider
modified: '2026-10-06'
name: Modern
nav: Providers
network: true
overview: 'Modern is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Dashboards API, Events API, Federation API, and 5 more. Tagged areas include Company, Heavy Equipment, Dealership, Field Service Management, and Work Orders.


  The Modern catalog on APIs.io includes 1 Spectral governance ruleset.


  Modern''s developer surface includes engineering blog, documentation, API reference, authentication, and 10 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Modern API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 1
  slug: modern-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 19.0
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 27.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/modern/modern-2026-08-07T183934.png
security:
- kind: authentication
  name: Modern Authentication
  slug: modern-authentication
  summary_line: http-basic/http-bearer · 2 schemes
- kind: domain-security
  name: Modern Domain Security
  slug: modern-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: Create and manage work orders
  slug: modern-manage-work-orders
  url: https://artifacts.apis.io/modern/skills/modern-manage-work-orders.md
- name: Update service status and notify the customer
  slug: modern-update-service-status
  url: https://artifacts.apis.io/modern/skills/modern-update-service-status.md
slug: modern
tags:
- Company
- Heavy Equipment
- Dealership
- Field Service Management
- Work Orders
- Customer Communication
- Notification
- Partner API
website: https://modernis.com/
---

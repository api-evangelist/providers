---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Site24x7 Agentic Access
  operation_count: 74
  slug: site24x7-agentic-access
  summary_line: 74 operations · 36 acting
api_count: 1
apis:
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Alert and alarm management
  name: Site24x7 Alarms API
  slug: site24x7-alarms-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Real-time status and health information
  name: Site24x7 Current Status API
  slug: site24x7-current-status-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Scheduled maintenance management
  name: Site24x7 Maintenance Windows API
  slug: site24x7-maintenance-windows-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Organize monitors into logical groups
  name: Site24x7 Monitor Groups API
  slug: site24x7-monitor-groups-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Create, retrieve, update, and delete monitors of all types
  name: Site24x7 Monitors API
  slug: site24x7-monitors-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Alert notification configuration
  name: Site24x7 Notification Profiles API
  slug: site24x7-notification-profiles-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Outage records and incident management
  name: Site24x7 Outages API
  slug: site24x7-outages-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Availability, performance, SLA, and custom reports
  name: Site24x7 Reports API
  slug: site24x7-reports-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Tag-based monitor organization
  name: Site24x7 Tags API
  slug: site24x7-tags-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: Performance threshold configuration
  name: Site24x7 Threshold Profiles API
  slug: site24x7-threshold-profiles-api
- baseURL: https://api.site24x7.com/api
  baseurl_source: declared
  description: User account administration
  name: Site24x7 Users API
  slug: site24x7-users-api
artifact_total: 38
collections:
- collection_type: open
  name: Site24x7 REST Alarms API
  slug: open-site24x7-alarms-api
- collection_type: open
  name: Site24x7 REST Alarms Current Status API
  slug: open-site24x7-current-status-api
- collection_type: open
  name: Site24x7 REST Alarms Maintenance Windows API
  slug: open-site24x7-maintenance-windows-api
- collection_type: open
  name: Site24x7 REST Alarms Monitor Groups API
  slug: open-site24x7-monitor-groups-api
- collection_type: open
  name: Site24x7 REST Alarms Monitors API
  slug: open-site24x7-monitors-api
- collection_type: open
  name: Site24x7 REST Alarms Notification Profiles API
  slug: open-site24x7-notification-profiles-api
- collection_type: open
  name: Site24x7 REST Alarms Outages API
  slug: open-site24x7-outages-api
- collection_type: open
  name: Site24x7 REST Alarms Reports API
  slug: open-site24x7-reports-api
- collection_type: open
  name: Site24x7 REST Alarms Tags API
  slug: open-site24x7-tags-api
- collection_type: open
  name: Site24x7 REST Alarms Threshold Profiles API
  slug: open-site24x7-threshold-profiles-api
- collection_type: open
  name: Site24x7 REST Alarms Users API
  slug: open-site24x7-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/site24x7/overview
- group: other
  href: https://artifacts.apis.io/site24x7/capabilities/site24x7-capability-edges.yml
  title: Site24x7 Business Capability Map
  type: CapabilityMap
  url: capabilities/site24x7-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/site24x7/agentic-access/site24x7-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/site24x7-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/site24x7/security/site24x7-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/site24x7-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/site24x7/security/site24x7-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/site24x7-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/site24x7/security/site24x7-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/site24x7-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/site24x7/authentication/site24x7-authentication.yml
  title: ''
  type: Authentication
  url: authentication/site24x7-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.site24x7.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.site24x7.com/help/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/site24x7
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/site24x7
- group: company
  title: ''
  type: Blog
  url: https://www.site24x7.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.site24x7.com/site24x7-pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.site24x7.com/
- group: other
  title: ''
  type: X
  url: https://x.com/Site24x7
- group: commercial
  href: https://artifacts.apis.io/site24x7/plans/site24x7-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/site24x7-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/site24x7/rate-limits/site24x7-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/site24x7-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/site24x7/finops/site24x7-finops.yml
  title: ''
  type: FinOps
  url: finops/site24x7-finops.yml
- group: other
  href: https://artifacts.apis.io/site24x7/compliance/site24x7-compliance.yml
  title: ''
  type: Attestations
  url: compliance/site24x7-compliance.yml
created: '2026-06-13'
description: Site24x7 is a full-stack cloud monitoring platform with a REST API for managing monitors, on-call schedules, alerts, SLAs, and accessing availability and performance metrics. The platform covers website uptime, server infrastructure, cloud services (AWS, Azure, GCP), application performance (APM), real user monitoring (RUM), network devices, databases, and synthetic transactions. The API uses OAuth 2.0 via the Zoho Developer Console and supports multiple regional data centers across the US, EU, India, Australia, Japan, Canada, UK, UAE, and Saudi Arabia.
examples:
- key_count: 15
  name: Create Monitor
  slug: create-monitor
- key_count: 3
  name: Monitor Response
  slug: monitor-response
- key_count: 3
  name: Status Count Response
  slug: status-count-response
finops:
- has_sources: false
  method: generated
  name: Site24x7 Finops
  primary_unit: ''
  service_category: ''
  slug: site24x7-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/site24x7.png
json_schemas:
- name: Monitor
  property_count: 14
  slug: monitor
- name: Outage
  property_count: 10
  slug: outage
- name: User
  property_count: 9
  slug: user
jsonld:
- class_count: 10
  name: Site24X7 Context
  property_count: 34
  slug: site24x7-context
layout: provider
modified: '2026-06-13'
name: Site24x7
nav: Providers
network: true
overview: 'Site24x7 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Alarms API, Current Status API, Maintenance Windows API, and 8 more. Tagged areas include Monitoring, Observability, Uptime, Infrastructure, and Cloud.


  The Site24x7 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Site24x7''s developer surface includes authentication, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Site24x7 Plans Pricing
  plan_count: 8
  slug: site24x7-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Site24x7 Rate Limits
  slug: site24x7-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Site24x7 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: site24x7-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 70.8
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/site24x7/site24x7-2026-06-20T193955.png
security:
- kind: authentication
  name: Site24x7 Authentication
  slug: site24x7-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Site24x7 Domain Security
  slug: site24x7-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Site24x7 Vulnerability Disclosure
  slug: site24x7-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Site24x7 Trust Center
  slug: site24x7-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR, CSA STAR
slug: site24x7
tags:
- Monitoring
- Observability
- Uptime
- Infrastructure
- Cloud
- APM
- SLA
- Alerts
- Synthetic Monitoring
- Real User Monitoring
- Network Monitoring
- Server Monitoring
- Website Monitoring
- On-Call
- Status Pages
website: https://www.site24x7.com/
---

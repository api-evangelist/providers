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
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Administrator-facing API for integrating NetBeez network-performance telemetry with external tools. v2 is a JSON API (read-write: create targets, run ad-hoc tests) documented on Postman at api.netbeez'
  name: NetBeez API
  slug: netbeez-api
artifact_total: 4
asyncapis:
- description: ''
  name: Netbeez Alerts Webhooks
  slug: netbeez-alerts-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://netbeez.net/
- group: docs
  title: ''
  type: Documentation
  url: https://help.netbeez.net/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.netbeez.net/en/
- group: docs
  title: ''
  type: APIReference
  url: https://help.netbeez.net/en/collections/11391846-integrations-and-api
- group: operate
  title: ''
  type: Support
  url: https://community.netbeez.net/
- group: company
  title: ''
  type: Blog
  url: https://netbeez.net/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://netbeez.net/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://netbeez.net/pricing#request-form
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netbeez.net/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netbeez.net/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.netbeez.net/en/collections/11391847-version-release-notes
- group: auth
  href: https://artifacts.apis.io/netbeez/security/netbeez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netbeez-domain-security.yml
- group: other
  href: https://artifacts.apis.io/netbeez/privacy/netbeez-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netbeez-privacy-policy.yml
created: '2026-07-17'
description: 'NetBeez is a network performance monitoring platform that measures the end-user experience across distributed enterprise, remote-worker, and Wi-Fi networks. Hardware and software agents (including Raspberry Pi, Docker, and network-device-hosted agents on Cisco, Extreme, Cumulus, and Nutanix gear) run continuous and ad-hoc tests — ping, HTTP, DNS, traceroute, path analysis, Wi-Fi, and cellular — and report granular one-second-interval metrics to a central dashboard for real-time alerting and historical troubleshooting. The NetBeez API lets dashboard administrators integrate this telemetry with external tools, reporting, and analytics: a JSON-based v2 API documented on Postman at api.netbeez.net supports read and write operations (create targets, run ad-hoc tests), while a deprecated read-only v1 Swagger API is served per-instance. Alerting integrates outbound via webhooks and pre-built connectors for PagerDuty, Slack, Splunk, Microsoft Teams, ServiceNow, SNMP, syslog, and email.
  NetBeez was surfaced as a portfolio company of Partech.'
image: https://netbeez.net/wp-content/uploads/2021/03/netbeez-logo.png
layout: provider
modified: '2026-07-20'
name: Netbeez
nav: Providers
network: true
overview: 'Netbeez is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure Saas, Network Monitoring, Network Performance Monitoring, and Observability.


  The Netbeez catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Netbeez''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, changelog, and 6 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 35.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 35.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netbeez/netbeez-2026-08-07T184928.png
security:
- kind: authentication
  name: Netbeez Authentication
  slug: netbeez-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Netbeez Domain Security
  slug: netbeez-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netbeez
tags:
- Company
- Infrastructure Saas
- Network Monitoring
- Network Performance Monitoring
- Observability
- Wi-Fi Monitoring
- Digital Experience Monitoring
website: https://netbeez.net/
---

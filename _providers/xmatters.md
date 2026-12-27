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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: xMatters Agentic Access
  operation_count: 36
  slug: xmatters-agentic-access
  summary_line: 36 operations · 17 acting
api_count: 1
apis:
- description: REST API for managing people, groups, devices, on-call schedules, events, conferences, scenarios, sites, and integrations in xMatters. The base URL identifies the customer instance and uses the path /
  name: xMatters REST API
  slug: rest-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The Devices API from xMatters — 2 operation(s) for devices.
  name: xMatters Devices API
  slug: xmatters-devices-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The Events API from xMatters — 3 operation(s) for events.
  name: xMatters Events API
  slug: xmatters-events-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The Groups API from xMatters — 3 operation(s) for groups.
  name: xMatters Groups API
  slug: xmatters-groups-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The Integrations API from xMatters — 1 operation(s) for integrations.
  name: xMatters Integrations API
  slug: xmatters-integrations-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The People API from xMatters — 4 operation(s) for people.
  name: xMatters People API
  slug: xmatters-people-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The Plans API from xMatters — 2 operation(s) for plans.
  name: xMatters Plans API
  slug: xmatters-plans-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The Scenarios API from xMatters — 1 operation(s) for scenarios.
  name: xMatters Scenarios API
  slug: xmatters-scenarios-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The Services API from xMatters — 1 operation(s) for services.
  name: xMatters Services API
  slug: xmatters-services-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The Shifts API from xMatters — 1 operation(s) for shifts.
  name: xMatters Shifts API
  slug: xmatters-shifts-api
- baseURL: https://{company}.xmatters.com/api/xm/1
  baseurl_source: declared
  description: The On Call API from xMatters — 1 operation(s) for on call.
  name: xMatters On Call API
  slug: xmatters-on-call-api
artifact_total: 28
collections:
- collection_type: open
  name: xMatters REST Devices API
  slug: open-xmatters-devices-api
- collection_type: open
  name: xMatters REST Devices Events API
  slug: open-xmatters-events-api
- collection_type: open
  name: xMatters REST Devices Groups API
  slug: open-xmatters-groups-api
- collection_type: open
  name: xMatters REST Devices Integrations API
  slug: open-xmatters-integrations-api
- collection_type: open
  name: xMatters REST Devices OnCall API
  slug: open-xmatters-oncall-api
- collection_type: open
  name: xMatters REST Devices People API
  slug: open-xmatters-people-api
- collection_type: open
  name: xMatters REST Devices Plans API
  slug: open-xmatters-plans-api
- collection_type: open
  name: xMatters REST Devices Scenarios API
  slug: open-xmatters-scenarios-api
- collection_type: open
  name: xMatters REST Devices Services API
  slug: open-xmatters-services-api
- collection_type: open
  name: xMatters REST Devices Shifts API
  slug: open-xmatters-shifts-api
- collection_type: open
  name: xMatters REST API
  slug: open-xmatters
common:
- group: other
  href: https://artifacts.apis.io/xmatters/capabilities/xmatters-capability-edges.yml
  title: xMatters Business Capability Map
  type: CapabilityMap
  url: capabilities/xmatters-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xmatters/agentic-access/xmatters-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xmatters-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xmatters/security/xmatters-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xmatters-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xmatters/security/xmatters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xmatters-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xmatters/authentication/xmatters-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xmatters-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xmatters/scopes/xmatters-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xmatters-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xmatters
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xmatters-inc
- group: company
  title: ''
  type: Website
  url: https://www.xmatters.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.xmatters.com/ondemand/
- group: docs
  title: ''
  type: API Documentation
  url: https://help.xmatters.com/xmapi/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xmatters.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.xmatters.com/signup-free-trial
- group: operate
  title: ''
  type: Support
  url: https://support.xmatters.com/
- group: other
  title: ''
  type: Terraform Provider
  url: https://registry.terraform.io/providers/xmatters/xmatters/latest/docs
- group: agent
  title: ''
  type: LlmsText
  url: https://xmatters.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.xmatters.com/blog/feed/
created: '2026-05-11'
description: xMatters is a service reliability platform that orchestrates intelligent communication, on-call management, and incident response workflows for IT operations, DevOps, and major incident teams. The platform routes signals from monitoring tools to the right people via multiple channels (voice, SMS, push, email, chat) and triggers automated remediation workflows via its integration builder and Flow Designer. The xMatters REST API provides full programmatic control over people, groups, on-call schedules, events, scenarios, and integrations using Basic auth, API keys, or OAuth 2.0.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xmatters.png
layout: provider
modified: '2026-05-11'
name: xMatters
nav: Providers
network: true
overview: 'xMatters publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Devices API, Events API, Groups API, and 8 more. Tagged areas include Incident Management, On-Call, Alerting, Service Reliability, and DevOps.


  The xMatters catalog on APIs.io includes 1 Spectral governance ruleset.


  xMatters'' developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: xMatters API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: xmatters-rules
scopes:
- name: xMatters Scopes
  scope_count: 0
  slug: xmatters-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 2.5
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xmatters/xmatters-2026-06-20T201707.png
security:
- kind: authentication
  name: xMatters Authentication
  slug: xmatters-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: xMatters Domain Security
  slug: xmatters-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: xMatters Trust Center
  slug: xmatters-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
slug: xmatters
tags:
- Incident Management
- On-Call
- Alerting
- Service Reliability
- DevOps
- Communications
- Workflow Automation
website: https://www.xmatters.com
---

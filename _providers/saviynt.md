---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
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
    openapi_examples: partial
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
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 6
  name: Saviynt Agentic Access
  operation_count: 11
  slug: saviynt-agentic-access
  summary_line: 11 operations · 7 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{tenant}.saviyntcloud.com/ECM/api
  baseurl_source: declared
  description: The Analytics API from Saviynt — 8 operation(s) for analytics.
  name: Saviynt Analytics API
  slug: saviynt-analytics-api
- baseURL: https://{tenant}.saviyntcloud.com/ECM/api
  baseurl_source: declared
  description: The Connections API from Saviynt, for connections.
  name: Saviynt Connections API
  slug: saviynt-connections-api
artifact_total: 29
collections:
- collection_type: open
  name: Saviynt Enterprise Identity Cloud (EIC) Analytics API
  slug: open-saviynt-analytics-api
common:
- group: other
  href: https://artifacts.apis.io/saviynt/capabilities/saviynt-capability-edges.yml
  title: Saviynt Business Capability Map
  type: CapabilityMap
  url: capabilities/saviynt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/saviynt/agentic-access/saviynt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saviynt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/saviynt/security/saviynt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/saviynt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/saviynt/security/saviynt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saviynt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saviynt.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saviyntcloud.com/bundle/API-Reference-Guide/page/Content/API-References.htm
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/saviynt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saviynt
- group: company
  title: ''
  type: Blog
  url: https://saviynt.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://saviynt.com/contact-us/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.saviynt.com/
- group: other
  title: ''
  type: X
  url: https://x.com/saviynt
- group: commercial
  href: https://artifacts.apis.io/saviynt/plans/saviynt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saviynt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/saviynt/rate-limits/saviynt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saviynt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saviynt/finops/saviynt-finops.yml
  title: ''
  type: FinOps
  url: finops/saviynt-finops.yml
created: '2026-06-13'
description: Saviynt is an identity governance and administration (IGA) platform providing REST APIs for managing user identities, access requests, SOD violations, certifications, and privileged access controls across enterprise environments. The Saviynt Enterprise Identity Cloud API enables CRUD operations on user, account, and entitlement records; access request and approval workflows; rule engineering; segregation of duties policy management; and identity analytics.
examples:
- key_count: 5
  name: Fetchcontrolattributes Request
  slug: fetchControlAttributes-request
- key_count: 4
  name: Fetchcontrollist Request
  slug: fetchControlList-request
- key_count: 5
  name: Fetchcontrollist Response 200
  slug: fetchControlList-response-200
- key_count: 6
  name: Fetchruntimecontrolsdata Request
  slug: fetchRuntimeControlsData-request
- key_count: 6
  name: Fetchruntimecontrolsdatav2 Request
  slug: fetchRuntimeControlsDataV2-request
finops:
- has_sources: false
  method: generated
  name: Saviynt Finops
  primary_unit: ''
  service_category: ''
  slug: saviynt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saviynt.png
json_schemas:
- name: FetchControlAttributesRequest
  property_count: 5
  slug: FetchControlAttributesRequest
- name: FetchControlDetailsESRequest
  property_count: 6
  slug: FetchControlDetailsESRequest
- name: FetchControlDetailsRequest
  property_count: 3
  slug: FetchControlDetailsRequest
- name: FetchControlListControl
  property_count: 10
  slug: FetchControlListControl
- name: FetchControlListESRequest
  property_count: 4
  slug: FetchControlListESRequest
- name: FetchControlListRequest
  property_count: 4
  slug: FetchControlListRequest
- name: FetchControlListResponse
  property_count: 5
  slug: FetchControlListResponse
- name: FetchRuntimeControlsDataRequest
  property_count: 6
  slug: FetchRuntimeControlsDataRequest
- name: FetchRuntimeControlsDataV2Request
  property_count: 6
  slug: FetchRuntimeControlsDataV2Request
- name: RunAnalyticsControlsRequest
  property_count: 5
  slug: RunAnalyticsControlsRequest
jsonld:
- class_count: 16
  name: Saviynt Context
  property_count: 5
  slug: saviynt-context
layout: provider
modified: '2026-06-13'
name: Saviynt
nav: Providers
network: true
overview: 'Saviynt publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Analytics API and Connections API. Tagged areas include Identity Governance, Identity Administration, Identity and Access Management, Privileged Access Management, and Segregation of Duties.


  The Saviynt catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Saviynt''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Saviynt Plans Pricing
  plan_count: 3
  slug: saviynt-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Saviynt Rate Limits
  slug: saviynt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Saviynt — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: saviynt-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Saviynt API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 1
  slug: saviynt-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 34.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.27
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 52.3
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/saviynt/saviynt-2026-06-20T193458.png
security:
- kind: domain-security
  name: Saviynt Domain Security
  slug: saviynt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Saviynt Trust Center
  slug: saviynt-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, PCI DSS, FedRAMP, FIPS 140
skill_count: 2
skills:
- name: saviynt-analytics-run
  slug: saviynt-analytics-run
  url: https://artifacts.apis.io/saviynt/skills/saviynt-analytics-run.md
- name: saviynt-create-or-view-connection
  slug: saviynt-create-or-view-connection
  url: https://artifacts.apis.io/saviynt/skills/saviynt-create-or-view-connection.md
slug: saviynt
tags:
- Identity Governance
- Identity Administration
- Identity and Access Management
- Privileged Access Management
- Segregation of Duties
- Security
website: https://saviynt.com
---

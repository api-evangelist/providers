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
  - '{''url'': ''https://delighted.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.qualtrics.com/delighted/ — a different registrable domain (delighted.com -> qualtrics.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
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
    error_semantics: false
    event_surface_described: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Delighted Agentic Access
  operation_count: 18
  slug: delighted-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.delighted.com
  baseurl_source: declared
  description: Manage Autopilot drip campaign configuration and membership
  name: Delighted Autopilot API
  slug: delighted-autopilot-api
- baseURL: https://api.delighted.com
  baseurl_source: declared
  description: Retrieve bounced email records
  name: Delighted Bounces API
  slug: delighted-bounces-api
- baseURL: https://api.delighted.com
  baseurl_source: declared
  description: Retrieve NPS and satisfaction metrics
  name: Delighted Metrics API
  slug: delighted-metrics-api
- baseURL: https://api.delighted.com
  baseurl_source: declared
  description: Manage people records for survey targeting
  name: Delighted People API
  slug: delighted-people-api
- baseURL: https://api.delighted.com
  baseurl_source: declared
  description: Create and retrieve survey responses
  name: Delighted Survey Responses API
  slug: delighted-survey-responses-api
- baseURL: https://api.delighted.com
  baseurl_source: declared
  description: Manage unsubscribe lists
  name: Delighted Unsubscribes API
  slug: delighted-unsubscribes-api
artifact_total: 26
collections:
- collection_type: open
  name: Delighted Autopilot API
  slug: open-delighted-autopilot-api
- collection_type: open
  name: Delighted Autopilot Bounces API
  slug: open-delighted-bounces-api
- collection_type: open
  name: Delighted Autopilot Metrics API
  slug: open-delighted-metrics-api
- collection_type: open
  name: Delighted Autopilot People API
  slug: open-delighted-people-api
- collection_type: open
  name: Delighted Autopilot Survey Responses API
  slug: open-delighted-survey-responses-api
- collection_type: open
  name: Delighted Autopilot Unsubscribes API
  slug: open-delighted-unsubscribes-api
common:
- group: other
  href: https://artifacts.apis.io/delighted/capabilities/delighted-capability-edges.yml
  title: Delighted Business Capability Map
  type: CapabilityMap
  url: capabilities/delighted-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/delighted/agentic-access/delighted-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/delighted-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/delighted/security/delighted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delighted-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/delighted/authentication/delighted-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delighted-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://delighted.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.delighted.com/docs/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/delighted
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/delighted-inc-/
- group: company
  title: ''
  type: Blog
  url: https://delighted.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://delighted.com/pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/delighted
- group: commercial
  href: https://artifacts.apis.io/delighted/plans/delighted-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/delighted-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/delighted/rate-limits/delighted-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/delighted-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/delighted/finops/delighted-finops.yml
  title: ''
  type: FinOps
  url: finops/delighted-finops.yml
created: '2026-06-13'
description: Delighted is an NPS and customer satisfaction survey platform with a REST API for managing surveys, collecting responses, segmenting results, and accessing trend data for CSAT, NPS, and CES. The API supports sending surveys to people, listing and adding survey responses, managing Autopilot configurations, retrieving metrics, handling webhooks, and managing unsubscribes and people records. Authentication is via HTTP Basic Auth using per-project API keys.
examples:
- key_count: 4
  name: Get Metrics
  slug: get-metrics
- key_count: 4
  name: List Survey Responses
  slug: list-survey-responses
- key_count: 4
  name: Send To Person
  slug: send-to-person
finops:
- has_sources: false
  method: generated
  name: Delighted Finops
  primary_unit: ''
  service_category: ''
  slug: delighted-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/delighted.png
json_schemas:
- name: Metrics
  property_count: 8
  slug: metrics
- name: Person
  property_count: 8
  slug: person
- name: SurveyResponse
  property_count: 12
  slug: survey-response
jsonld:
- class_count: 1
  name: Delighted Context
  property_count: 42
  slug: delighted-context
layout: provider
modified: '2026-06-13'
name: Delighted
nav: Providers
network: true
overview: 'Delighted publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Autopilot API, Bounces API, Metrics API, and 3 more. Tagged areas include NPS, CSAT, CES, Customer Effort Score, and Surveys.


  The Delighted catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Delighted''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Delighted Plans Pricing
  plan_count: 6
  slug: delighted-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Delighted Rate Limits
  slug: delighted-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Delighted — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: delighted-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 22.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 52.6
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 23.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/delighted/delighted-2026-06-20T175852.png
security:
- kind: authentication
  name: Delighted Authentication
  slug: delighted-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Delighted Domain Security
  slug: delighted-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: delighted
tags:
- NPS
- CSAT
- CES
- Customer Effort Score
- Surveys
- Customer Experience
- Feedback
- eNPS
website: https://delighted.com/
---

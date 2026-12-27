---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.astravue.com
  baseurl_source: declared
  description: 'Astravue API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: Astravue API
  slug: astravue-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/astravue-com/capabilities/astravue-com-capability-edges.yml
  title: Astravue Business Capability Map
  type: CapabilityMap
  url: capabilities/astravue-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/astravue-com/vendors/astravue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astravue-com-vendors.yml
- group: operate
  href: https://artifacts.apis.io/astravue-com/rate-limits/astravue-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/astravue-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/astravue-com/plans/astravue-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/astravue-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/astravue-com/rules/astravue-com-rules.yml
  title: ''
  type: Spectral
  url: rules/astravue-com-rules.yml
- group: design
  href: https://artifacts.apis.io/astravue-com/json-ld/astravue-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/astravue-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/astravue-com/vocabulary/astravue-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/astravue-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/astravue-com/data-model/astravue-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/astravue-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/astravue-com/authentication/astravue-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/astravue-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/astravue-com/conformance/astravue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astravue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/astravue-com/llms/astravue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astravue-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/astravue-com/well-known/astravue-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astravue-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/astravue-com/hosts/astravue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astravue-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.astravue.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://astravue.com/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.astravue.com/portal/en/kb/onboarding-with-astravue
- group: docs
  title: ''
  type: Documentation
  url: https://docs.astravue.com/
- group: auth
  href: https://artifacts.apis.io/astravue-com/security/astravue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astravue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://astravue.com/
- group: company
  title: ''
  type: Blog
  url: https://astravue.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://astravue.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://astravue.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astravue.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/astravue-com/terms/astravue-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astravue-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astravue-com/privacy/astravue-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astravue-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astravue-com/eligibility/astravue-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astravue-com-eligibility.yml
created: '2026-11-01'
description: Astravue provides project profitability software tailored for agencies and professional services firms. The platform delivers real-time margin visibility per project, automatically flags idle capacity, surfaces unbilled hours, and catches scope-creep the moment it occurs. With dashboards, forecasting tools, and integrations to popular workflows, Astravue helps firms maximize revenue, control costs, and prevent budget overruns.
image: https://astravue.com/wp-content/uploads/2026/10/1_1-512px-_-512-px.jpg-1.jpeg
json_schemas:
- name: GetV1TasksCommentsResponse
  property_count: 5
  slug: astravue-com-get-v1-tasks-comments-response
- name: PostV1SpacesProjectsResponse
  property_count: 22
  slug: astravue-com-post-v1-spaces-projects-response
- name: PostV1SpacesProjectsTasksResponse
  property_count: 22
  slug: astravue-com-post-v1-spaces-projects-tasks-response
- name: PostV1TimeTrackProjectsTasksManualResponse
  property_count: 5
  slug: astravue-com-post-v1-time-track-projects-tasks-manual-response
- name: PostV1TimeTrackProjectsTasksRangeResponse
  property_count: 5
  slug: astravue-com-post-v1-time-track-projects-tasks-range-response
- name: PutV1SpacesProjectsResponse
  property_count: 22
  slug: astravue-com-put-v1-spaces-projects-response
jsonld:
- class_count: 34
  name: Astravue Com Context
  property_count: 82
  slug: astravue-com-context
layout: provider
modified: '2026-11-01'
name: Astravue
nav: Providers
network: true
overview: 'Astravue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, Profitability, Software-as-a-Service, Agencies, and Professional Services.


  The Astravue catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Astravue''s developer surface includes authentication, support, changelog, getting-started guide, documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Astravue Plans Pricing
  plan_count: 3
  slug: astravue-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Astravue Rate Limits
  slug: astravue-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Astravue API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: astravue-com-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 44.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.47
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astravue-com/astravue-com-2026-12-08T193112.png
security:
- kind: authentication
  name: Astravue Authentication
  slug: astravue-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Astravue Domain Security
  slug: astravue-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: astravue-com
tags:
- Project Management
- Profitability
- Software-as-a-Service
- Agencies
- Professional Services
website: https://astravue.com/
---

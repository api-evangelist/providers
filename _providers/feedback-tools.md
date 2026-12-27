---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Feedback Tools provides a platform for collecting user feedback via web interface.
  name: Feedback Tools API
  slug: feedback-tools-api-2
- description: 'Feedback.tools API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Feedback.tools API
  slug: feedback-tools-api
artifact_total: 10
asyncapis:
- description: ''
  name: Feedback Tools Webhooks
  slug: feedback-tools-webhooks
common:
- group: other
  href: https://artifacts.apis.io/feedback-tools/capabilities/feedback-tools-capability-edges.yml
  title: Feedback.tools Business Capability Map
  type: CapabilityMap
  url: capabilities/feedback-tools-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/feedback-tools/plans/feedback-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedback-tools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feedback-tools/rules/feedback-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/feedback-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/feedback-tools/json-ld/feedback-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feedback-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/feedback-tools/vocabulary/feedback-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feedback-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feedback-tools/asyncapi/feedback-tools-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/feedback-tools-webhooks.yml
- group: design
  href: https://artifacts.apis.io/feedback-tools/data-model/feedback-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feedback-tools-data-model.yml
- group: operate
  href: https://artifacts.apis.io/feedback-tools/changelog/feedback-tools-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/feedback-tools-changelog.yml
- group: auth
  href: https://artifacts.apis.io/feedback-tools/authentication/feedback-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedback-tools-authentication.yml
- group: design
  href: https://artifacts.apis.io/feedback-tools/conformance/feedback-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedback-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedback-tools/llms/feedback-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedback-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/feedback-tools/well-known/feedback-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedback-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedback-tools/hosts/feedback-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedback-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedback-tools/vendors/feedback-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedback-tools-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://feedback.tools/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedback.tools/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedback.tools/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://feedback.tools/pricing
- group: start
  title: ''
  type: Login
  url: https://feedback.tools/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://feedback.tools/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.tools/changelog
- group: company
  title: ''
  type: Blog
  url: https://feedback.tools/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://feedback.tools/react-feedback-surveys/docs
- group: auth
  href: https://artifacts.apis.io/feedback-tools/security/feedback-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedback-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedback.tools/
coverage:
  checked: '2026-11-07'
  detail: Documentation pages exist but no machine‑readable API contract was found.
  evidence:
  - status: 200
    url: https://feedback.tools/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Feedback.tools provides a customer feedback analytics platform that collects feedback in‑app or by email, uses AI to group responses into ranked themes, and helps product teams understand why users churn and what to build next. Unlimited responses are available on every plan, with live setup in minutes, making it easy for businesses to gather actionable insights and improve their offerings.
image: https://feedback.tools/images/opengraph/default.jpg
json_schemas:
- name: PostApiPublicV2SurveysRequest
  property_count: 1
  slug: feedback-tools-post-api-public-v2-surveys-request
- name: PostApiPublicV2SurveysSurveyuuidRequest
  property_count: 1
  slug: feedback-tools-post-api-public-v2-surveys-surveyuuid-request
jsonld:
- class_count: 2
  name: Feedback Tools Context
  property_count: 1
  slug: feedback-tools-context
layout: provider
modified: '2026-11-07'
name: Feedback.tools
nav: Providers
network: true
overview: 'Feedback.tools is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Feedback, Analytics, Customers, Artificial Intelligence, and Software-as-a-Service.


  The Feedback.tools catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Feedback.tools'' developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, and 19 more developer resources.'
plans:
- name: Feedback.tools Plans Pricing
  plan_count: 1
  slug: feedback-tools-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Feedback.tools API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: feedback-tools-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 36.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.92
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.4
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 36.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Feedback.tools Authentication
  slug: feedback-tools-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Feedback.tools Domain Security
  slug: feedback-tools-domain-security
  summary_line: TLSv1.3
slug: feedback-tools
tags:
- Feedback
- Analytics
- Customers
- Artificial Intelligence
- Software-as-a-Service
website: https://feedback.tools/
---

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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for QuestionPunk, documented at the Developers page.
  name: QuestionPunk API
  slug: questionpunk-api
- description: 'QuestionPunk API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: QuestionPunk API
  slug: questionpunk-com-api
artifact_total: 16
asyncapis:
- description: ''
  name: Questionpunk Com Webhooks
  slug: questionpunk-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/questionpunk-com/plans/questionpunk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/questionpunk-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/questionpunk-com/rules/questionpunk-com-rules.yml
  title: ''
  type: Spectral
  url: rules/questionpunk-com-rules.yml
- group: design
  href: https://artifacts.apis.io/questionpunk-com/json-ld/questionpunk-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/questionpunk-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/questionpunk-com/vocabulary/questionpunk-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/questionpunk-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/questionpunk-com/asyncapi/questionpunk-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/questionpunk-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/questionpunk-com/data-model/questionpunk-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/questionpunk-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.questionpunk.com/trust
- group: auth
  title: ''
  type: Security
  url: https://www.questionpunk.com/trust#contact
- group: auth
  href: https://artifacts.apis.io/questionpunk-com/authentication/questionpunk-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/questionpunk-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/questionpunk-com/conformance/questionpunk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/questionpunk-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/questionpunk-com/llms/questionpunk-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/questionpunk-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/questionpunk-com/well-known/questionpunk-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/questionpunk-com-security.txt
- group: auth
  href: https://artifacts.apis.io/questionpunk-com/well-known/questionpunk-com-questionpunk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/questionpunk-com-questionpunk-security.txt
- group: auth
  href: https://artifacts.apis.io/questionpunk-com/well-known/questionpunk-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/questionpunk-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/questionpunk-com/well-known/questionpunk-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/questionpunk-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/questionpunk-com/hosts/questionpunk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/questionpunk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/questionpunk-com/vendors/questionpunk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/questionpunk-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.questionpunk.com/support/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.questionpunk.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.questionpunk.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.questionpunk.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.questionpunk.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://www.questionpunk.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.questionpunk.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.questionpunk.com/developers
- group: auth
  href: https://artifacts.apis.io/questionpunk-com/security/questionpunk-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/questionpunk-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/questionpunk-com/security/questionpunk-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/questionpunk-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/questionpunk-com/security/questionpunk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/questionpunk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.questionpunk.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.questionpunk.com/mcp
  - status: 200
    url: https://questionpunk.com/
  reason: partner-login
  state: gated
created: '2026-11-22'
description: QuestionPunk builds AI‑powered surveys and interviews, letting researchers design questionnaires, run automated AI interviews, and analyze results in one platform. Founded by Jake, a former journalist and data engineer, the service grew from experiments interviewing people in Ukraine to a full‑stack tool that supports text and voice interactions, customizable prompts, and model selection. It aims to democratize research by making it easy for anyone to collect and understand qualitative data at scale.
image: https://www.questionpunk.com/opengraph-image
json_schemas:
- name: GetTemplatesResponse
  property_count: 2
  slug: questionpunk-com-get-templates-response
- name: PostSurveysFromTemplateRequest
  property_count: 3
  slug: questionpunk-com-post-surveys-from-template-request
- name: PostSurveysFromTemplateResponse
  property_count: 1
  slug: questionpunk-com-post-surveys-from-template-response
- name: PostSurveysSurveyidPublishResponse
  property_count: 1
  slug: questionpunk-com-post-surveys-surveyid-publish-response
- name: PostWebhooksRequest
  property_count: 2
  slug: questionpunk-com-post-webhooks-request
- name: PostWebhooksResponse
  property_count: 1
  slug: questionpunk-com-post-webhooks-response
jsonld:
- class_count: 7
  name: Questionpunk Com Context
  property_count: 7
  slug: questionpunk-com-context
layout: provider
modified: '2026-11-22'
name: QuestionPunk
nav: Providers
network: true
overview: 'QuestionPunk is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Surveys, Interviews, Research, and Platform.


  The QuestionPunk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  QuestionPunk''s developer surface includes authentication, support, documentation, pricing, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: QuestionPunk Plans Pricing
  plan_count: 4
  slug: questionpunk-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: QuestionPunk API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: questionpunk-com-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 43.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 32.2
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: QuestionPunk Authentication
  slug: questionpunk-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: QuestionPunk Domain Security
  slug: questionpunk-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: QuestionPunk Vulnerability Disclosure
  slug: questionpunk-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: QuestionPunk Trust Center
  slug: questionpunk-com-trust-center
  summary_line: HIPAA, GDPR
slug: questionpunk-com
tags:
- Artificial Intelligence
- Surveys
- Interviews
- Research
- Platform
website: https://www.questionpunk.com/
---

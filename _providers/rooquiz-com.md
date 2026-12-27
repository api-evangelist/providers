---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://your-domain/api/v1
  baseurl_source: declared
  description: 'RooQuiz API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: RooQuiz API
  slug: rooquiz-com-api
artifact_total: 11
asyncapis:
- description: ''
  name: Rooquiz Com Webhooks
  slug: rooquiz-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/rooquiz-com/plans/rooquiz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rooquiz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rooquiz-com/rules/rooquiz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rooquiz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rooquiz-com/json-ld/rooquiz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rooquiz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rooquiz-com/vocabulary/rooquiz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rooquiz-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rooquiz-com/asyncapi/rooquiz-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rooquiz-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rooquiz-com/data-model/rooquiz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rooquiz-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://rooquiz.com/trust
- group: auth
  href: https://artifacts.apis.io/rooquiz-com/security/rooquiz-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rooquiz-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/rooquiz-com/conformance/rooquiz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rooquiz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rooquiz-com/llms/rooquiz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rooquiz-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/rooquiz-com/well-known/rooquiz-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rooquiz-com-security.txt
- group: agent
  href: https://artifacts.apis.io/rooquiz-com/well-known/rooquiz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rooquiz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rooquiz-com/hosts/rooquiz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rooquiz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rooquiz-com/vendors/rooquiz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rooquiz-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rooquiz.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rooquiz.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://rooquiz.com/pricing
- group: start
  title: ''
  type: Login
  url: https://rooquiz.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rooquiz
- group: company
  title: ''
  type: Blog
  url: https://blog.rooquiz.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rooquiz.com/en/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rooquiz.com/
- group: auth
  href: https://artifacts.apis.io/rooquiz-com/security/rooquiz-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rooquiz-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rooquiz-com/security/rooquiz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rooquiz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rooquiz-com/security/rooquiz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rooquiz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rooquiz.com/
created: '2026-11-23'
description: RooQuiz is a lightweight quiz and assessment builder for coaches, marketers, creators, and schools. It offers free and paid plans, allowing users to create interactive quiz funnels from templates or AI assistance, embed them on websites, capture leads, and integrate with tools like Slack, email, and Cal.com. The platform aims to turn quiz responses into leads and shareable moments, supporting unlimited quizzes and responses on the free tier.
image: https://rooquiz.com/api/og?locale=en-US
json_schemas:
- name: GetApiV1FormsIdResponse
  property_count: 15
  slug: rooquiz-com-get-api-v1-forms-id-response
- name: GetApiV1RecordsIdResponse
  property_count: 11
  slug: rooquiz-com-get-api-v1-records-id-response
- name: GetApiV1RecordsResponse
  property_count: 1
  slug: rooquiz-com-get-api-v1-records-response
jsonld:
- class_count: 3
  name: Rooquiz Com Context
  property_count: 25
  slug: rooquiz-com-context
layout: provider
modified: '2026-11-23'
name: RooQuiz
nav: Providers
network: true
overview: 'RooQuiz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Quiz Builder and Integration.


  The RooQuiz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RooQuiz''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: RooQuiz Plans Pricing
  plan_count: 2
  slug: rooquiz-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: RooQuiz API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: rooquiz-com-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 38.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.58
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 30.9
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 40.6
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
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RooQuiz Domain Security
  slug: rooquiz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RooQuiz Vulnerability Disclosure
  slug: rooquiz-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: RooQuiz Trust Center
  slug: rooquiz-com-trust-center
  summary_line: GDPR
slug: rooquiz-com
tags:
- Quiz Builder
- Integration
website: https://rooquiz.com/
---

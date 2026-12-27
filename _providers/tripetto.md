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
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Tripetto Agentic Access
  operation_count: 10
  slug: tripetto-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- description: Tripetto supports outbound webhooks that deliver form response data to external services and automation platforms including Make, Zapier, and Pabbly Connect. Custom webhook endpoints receive form subm
  name: Tripetto Webhooks
  slug: tripetto-webhooks
- baseURL: https://tripetto.com
  baseurl_source: spec
  description: Create and manage form definitions
  name: Tripetto Forms API
  slug: tripetto-forms-api
- baseURL: https://tripetto.com
  baseurl_source: spec
  description: Access collected form response data
  name: Tripetto Responses API
  slug: tripetto-responses-api
- baseURL: https://tripetto.com
  baseurl_source: spec
  description: Configure outbound webhook integrations
  name: Tripetto Webhooks API
  slug: tripetto-webhooks-api
artifact_total: 25
collections:
- collection_type: postman
  name: Tripetto FormBuilder SDK Forms API
  slug: postman-tripetto-forms-api
- collection_type: postman
  name: Tripetto FormBuilder SDK Forms Responses API
  slug: postman-tripetto-responses-api
- collection_type: postman
  name: Tripetto FormBuilder SDK Forms Webhooks API
  slug: postman-tripetto-webhooks-api
- collection_type: open
  name: Tripetto FormBuilder SDK API
  slug: open-tripetto-form-builder
- collection_type: open
  name: Tripetto FormBuilder SDK Forms API
  slug: open-tripetto-forms-api
- collection_type: open
  name: Tripetto FormBuilder SDK Forms Responses API
  slug: open-tripetto-responses-api
- collection_type: open
  name: Tripetto FormBuilder SDK Forms Webhooks API
  slug: open-tripetto-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/tripetto/plans/tripetto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tripetto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tripetto/rate-limits/tripetto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tripetto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tripetto/finops/tripetto-finops.yml
  title: ''
  type: FinOps
  url: finops/tripetto-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tripetto/overview
- group: agent
  href: https://artifacts.apis.io/tripetto/agentic-access/tripetto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tripetto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tripetto/security/tripetto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripetto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tripetto/authentication/tripetto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tripetto-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://tripetto.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tripetto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tripetto
- group: company
  title: ''
  type: Website
  url: https://tripetto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tripetto.com/sdk/docs/
- group: operate
  title: ''
  type: Help Center
  url: https://tripetto.com/help/
- group: learn
  title: ''
  type: Tutorials
  url: https://tripetto.com/tutorials/
- group: commercial
  title: ''
  type: Pricing
  url: https://tripetto.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://gitlab.com/tripetto
- group: build
  title: ''
  type: npm Organization
  url: https://www.npmjs.com/org/tripetto
- group: start
  title: ''
  type: Login
  url: https://tripetto.com/app/sign-in/
- group: start
  title: ''
  type: Signup
  url: https://tripetto.com/app/sign-up/
- group: docs
  href: https://artifacts.apis.io/tripetto/openapi/_original/tripetto-form-builder-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tripetto-form-builder-openapi.yml
- group: docs
  href: https://artifacts.apis.io/tripetto/json-schema/tripetto-form-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tripetto-form-schema.json
- group: docs
  href: https://artifacts.apis.io/tripetto/json-schema/tripetto-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tripetto-response-schema.json
- group: design
  href: https://artifacts.apis.io/tripetto/json-structure/tripetto-form-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tripetto-form-structure.json
- group: design
  href: https://artifacts.apis.io/tripetto/json-ld/tripetto-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tripetto-context.jsonld
- group: design
  href: https://artifacts.apis.io/tripetto/rules/tripetto-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tripetto-rules.yml
- group: design
  href: https://artifacts.apis.io/tripetto/vocabulary/tripetto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tripetto-vocabulary.yml
created: '2026-03-16'
description: Tripetto is a powerful form builder platform and SDK that enables developers to create smart, conversational forms and surveys with advanced conditional logic. The platform provides a JavaScript/TypeScript SDK for embedding form builders and runners into web applications, along with webhook capabilities for delivering form responses to external services and automation platforms.
examples:
- key_count: 3
  name: Tripetto List Form Responses Example
  slug: tripetto-list-form-responses-example
- key_count: 3
  name: Tripetto List Forms Example
  slug: tripetto-list-forms-example
finops:
- has_sources: false
  method: generated
  name: Tripetto Finops
  primary_unit: request
  service_category: API
  slug: tripetto-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tripetto.png
json_schemas:
- name: Tripetto Form
  property_count: 7
  slug: tripetto-form
- name: Tripetto Form Response
  property_count: 5
  slug: tripetto-response
json_structures:
- name: Tripetto Form Structure
  property_count: 0
  slug: tripetto-form-structure
jsonld:
- class_count: 29
  name: Tripetto Context
  property_count: 0
  slug: tripetto-context
layout: provider
modified: '2026-05-19'
name: Tripetto
nav: Providers
network: true
overview: 'Tripetto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Forms API, Responses API, Webhooks API, and 1 more. Tagged areas include Forms, Surveys, Form Builder, No-Code, and SDK.


  The Tripetto catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tripetto''s developer surface includes authentication, engineering blog, documentation, pricing, signup flow, and 21 more developer resources.'
plans:
- name: Tripetto Plans Pricing
  plan_count: 3
  slug: tripetto-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Tripetto Rate Limits
  slug: tripetto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Tripetto — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: tripetto-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Tripetto API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: tripetto-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 70.7
    developer_ergonomics: 40.7
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tripetto/tripetto-2026-06-20T195723.png
security:
- kind: authentication
  name: Tripetto Authentication
  slug: tripetto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tripetto Domain Security
  slug: tripetto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tripetto
tags:
- Forms
- Surveys
- Form Builder
- No-Code
- SDK
- Webhook
website: https://tripetto.com/
---

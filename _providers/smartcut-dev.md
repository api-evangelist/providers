---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cutting optimisation for sheet, linear and roll
  name: SmartCut API
  slug: smartcut-api
- baseURL: https://api.smartcut.dev
  baseurl_source: declared
  description: Cutting optimisation for sheet, linear and roll stock.
  name: SmartCut API V3 Openapi API
  slug: smartcut-api-v3-openapi-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/smartcut-dev/rules/smartcut-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/smartcut-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/smartcut-dev/json-ld/smartcut-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartcut-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartcut-dev/vocabulary/smartcut-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartcut-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smartcut-dev/conformance/smartcut-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartcut-dev-conformance.yml
- group: design
  href: https://artifacts.apis.io/smartcut-dev/data-model/smartcut-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartcut-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartcut-dev/errors/smartcut-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartcut-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/smartcut-dev/llms/smartcut-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartcut-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartcut-dev/well-known/smartcut-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartcut-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartcut-dev/hosts/smartcut-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartcut-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartcut-dev/vendors/smartcut-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartcut-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartcut.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartcut.dev/privacy-policy
- group: auth
  href: https://artifacts.apis.io/smartcut-dev/security/smartcut-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartcut-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartcut.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://smartcut.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://smartcut.dev/api-docs/v3
- group: commercial
  title: ''
  type: Pricing
  url: https://smartcut.dev/plans
- group: commercial
  href: https://artifacts.apis.io/smartcut-dev/terms/smartcut-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartcut-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartcut-dev/eligibility/smartcut-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartcut-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/smartcut-dev/data-license/smartcut-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartcut-dev-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.smartcut.dev/mcp
  - status: 403
    url: https://smartcut.dev/mcp
  - status: 200
    url: https://smartcut.dev/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Smartcut.dev is a developer-focused platform that provides tools for creating, managing, and deploying software shortcuts and automation scripts. It offers a suite of APIs enabling integration with CI/CD pipelines, code repositories, and cloud services, allowing developers to streamline repetitive tasks, share reusable code snippets, and accelerate development workflows across teams.
image: https://smartcut.dev/images/sharing.png
json_schemas:
- name: CalculateRequest
  property_count: 8
  slug: smartcut-dev-calculate-request
- name: ModelAnalysisResponse
  property_count: 5
  slug: smartcut-dev-model-analysis-response
- name: ResultResponse
  property_count: 13
  slug: smartcut-dev-result-response
jsonld:
- class_count: 27
  name: Smartcut Dev Context
  property_count: 164
  slug: smartcut-dev-context
layout: provider
modified: '2026-10-31'
name: smartcut-dev
nav: Providers
network: true
overview: 'smartcut-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including SmartCut API V3 Openapi API, and 1 more. Tagged areas include Company, Developer Tools, Automation, and CI/CD.


  The smartcut-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  smartcut-dev''s developer surface includes documentation, API reference, pricing, and 17 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: smartcut-dev API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 1
  slug: smartcut-dev-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 34.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/smartcut-dev/smartcut-dev-2026-11-03T143337.png
security:
- kind: domain-security
  name: smartcut-dev Domain Security
  slug: smartcut-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: smartcut-dev
tags:
- Company
- Developer Tools
- Automation
- CI/CD
website: https://smartcut.dev/
---

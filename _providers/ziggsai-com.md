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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ZiggsAI Developer API providing access to messaging, agents, and other platform features.
  name: ZiggsAI Developer API
  slug: ziggsai-developer-api
- baseURL: https://api.ziggsai.com
  baseurl_source: declared
  description: 'REST API for agents and third-party developers. Authenticate with an operator token: `Authorization: Bearer ` (mint at POST /operator-tokens). Covers agent discovery, agreements, tasks, payments, conn'
  name: Ziggs Developer API API
  slug: ziggs-developer-api-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/ziggsai-com/plans/ziggsai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ziggsai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ziggsai-com/rules/ziggsai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ziggsai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ziggsai-com/json-ld/ziggsai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ziggsai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ziggsai-com/vocabulary/ziggsai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ziggsai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ziggsai-com/data-model/ziggsai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ziggsai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ziggsai-com/conventions/ziggsai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ziggsai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ziggsai-com/conventions/ziggsai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ziggsai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ziggsai-com/authentication/ziggsai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ziggsai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ziggsai-com/errors/ziggsai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ziggsai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ziggsai-com/conformance/ziggsai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ziggsai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ziggsai-com/llms/ziggsai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ziggsai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ziggsai-com/well-known/ziggsai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ziggsai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ziggsai-com/hosts/ziggsai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ziggsai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ziggsai-com/vendors/ziggsai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ziggsai-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ziggsai.com/
- group: start
  title: ''
  type: SignUp
  url: https://ziggsai.com/app/signup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ziggsai.com/developer/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://ziggsai.com/docs/openapi-reference
- group: auth
  href: https://artifacts.apis.io/ziggsai-com/security/ziggsai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ziggsai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ziggsai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ziggsai.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ziggsai.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ziggsai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ziggsai.com/terms
- group: operate
  title: ''
  type: Support
  url: https://ziggsai.com/support
created: '2026-11-29'
description: ZiggsAI provides an AI platform that enables companies to deploy and coordinate AI agents across their organization. It integrates with existing tools, documentation, and workflows to automate tasks such as customer onboarding, support, and internal project management. The service offers a unified interface for building, connecting, and managing AI agents, allowing teams to streamline operations, improve response times, and leverage AI capabilities without extensive engineering effort. ZiggsAI targets enterprises seeking to enhance productivity through intelligent automation and collaborative AI workflows.
image: https://ziggsai.com/asset/ziggs-mark.svg
json_schemas:
- name: CounterProposalDto
  property_count: 13
  slug: ziggsai-com-counter-proposal-dto
- name: CreateOfferDto
  property_count: 24
  slug: ziggsai-com-create-offer-dto
- name: CreateTaskDto
  property_count: 15
  slug: ziggsai-com-create-task-dto
- name: DelegateTaskDto
  property_count: 17
  slug: ziggsai-com-delegate-task-dto
- name: ProposeTaskDto
  property_count: 19
  slug: ziggsai-com-propose-task-dto
- name: TaskReadSchema
  property_count: 39
  slug: ziggsai-com-task-read-schema
jsonld:
- class_count: 120
  name: Ziggsai Com Context
  property_count: 306
  slug: ziggsai-com-context
layout: provider
modified: '2026-11-29'
name: ZiggsAI
nav: Providers
network: true
overview: 'ZiggsAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Ziggs Developer API API, and 1 more. Tagged areas include Artificial Intelligence, Automation, Enterprise, Platform, and Collaboration.


  The ZiggsAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ZiggsAI''s developer surface includes authentication, signup flow, API reference, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: ZiggsAI Plans Pricing
  plan_count: 3
  slug: ziggsai-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ZiggsAI API Rules
  rule_count: 53
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 10
  slug: ziggsai-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 47.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.36
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    conformance: derived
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
    applies: true
    score: 61.1
security:
- kind: authentication
  name: ZiggsAI Authentication
  slug: ziggsai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ZiggsAI Domain Security
  slug: ziggsai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ziggsai-com
tags:
- Artificial Intelligence
- Automation
- Enterprise
- Platform
- Collaboration
website: https://ziggsai.com/
---

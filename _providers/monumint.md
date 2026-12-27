---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  score: 24.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Monumint provides a Voice AI API for financial institutions.
  name: Monumint API
  slug: monumint-api-2
- description: Monumint API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Monumint API
  slug: monumint-api
artifact_total: 13
asyncapis:
- description: ''
  name: Monumint Webhooks
  slug: monumint-webhooks
common:
- group: other
  href: https://artifacts.apis.io/monumint/vendors/monumint-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monumint-vendors.yml
- group: design
  href: https://artifacts.apis.io/monumint/rules/monumint-rules.yml
  title: ''
  type: Spectral
  url: rules/monumint-rules.yml
- group: design
  href: https://artifacts.apis.io/monumint/json-ld/monumint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monumint-context.jsonld
- group: design
  href: https://artifacts.apis.io/monumint/vocabulary/monumint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monumint-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/monumint/asyncapi/monumint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/monumint-webhooks.yml
- group: design
  href: https://artifacts.apis.io/monumint/data-model/monumint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monumint-data-model.yml
- group: auth
  href: https://artifacts.apis.io/monumint/authentication/monumint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monumint-authentication.yml
- group: design
  href: https://artifacts.apis.io/monumint/conformance/monumint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monumint-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monumint/llms/monumint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monumint-llms.txt
- group: other
  href: https://artifacts.apis.io/monumint/a2a/monumint-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/monumint-a2a.yml
- group: agent
  href: https://artifacts.apis.io/monumint/well-known/monumint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monumint-well-known.yml
- group: other
  href: https://artifacts.apis.io/monumint/hosts/monumint-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monumint-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monumint.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monumint.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://monumint.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.monumint.com/api-reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monumint.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Monumint
- group: auth
  href: https://artifacts.apis.io/monumint/security/monumint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monumint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monumint.com
created: '2026-12-22'
description: Monumint provides Voice AI solutions for financial institutions, enabling conversational experiences across the entire financial journey, including account opening, loan origination, servicing, and collections. The platform leverages advanced natural language processing to streamline customer interactions, improve efficiency, and enhance satisfaction for banks and fintechs.
image: https://framerusercontent.com/images/Ax9R4c2GeKu9iRm7jpnGPzUsYM.png
json_schemas:
- name: GetApiV1LeadsA9D0A790201B47E984EdCc7Eed1270C5Response
  property_count: 21
  slug: monumint-get-api-v1-leads-a9-d0-a790201-b47-e984-ed-cc7-eed1270-c5-response
- name: GetApiV1LeadsResponse
  property_count: 10
  slug: monumint-get-api-v1-leads-response
- name: GetLeadsResponse
  property_count: 11
  slug: monumint-get-leads-response
- name: PostApiV1LeadsRequest
  property_count: 9
  slug: monumint-post-api-v1-leads-request
- name: PostApiV1LeadsResponse
  property_count: 19
  slug: monumint-post-api-v1-leads-response
- name: PutApiV1LeadsResponse
  property_count: 19
  slug: monumint-put-api-v1-leads-response
jsonld:
- class_count: 13
  name: Monumint Context
  property_count: 44
  slug: monumint-context
layout: provider
modified: '2026-12-22'
name: Monumint
nav: Providers
network: true
overview: 'Monumint is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Voice AI, Conversational Banking, Natural Language Processing, and Customer Experience.


  The Monumint catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Monumint''s developer surface includes authentication, engineering blog, API reference, documentation, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Monumint API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: monumint-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 28.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.77
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 11.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Monumint Authentication
  slug: monumint-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Monumint Domain Security
  slug: monumint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monumint
tags:
- Fintech
- Voice AI
- Conversational Banking
- Natural Language Processing
- Customer Experience
website: https://monumint.com
---

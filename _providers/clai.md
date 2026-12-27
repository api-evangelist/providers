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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Clai connects real estate developer building launches, Realtor distribution and transaction operations in one coordinated foundation.
  name: Clai API
  slug: clai-api-2
- baseURL: https://app.goclai.com
  baseurl_source: declared
  description: Clai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Clai API
  slug: clai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/clai/plans/clai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clai/rules/clai-rules.yml
  title: ''
  type: Spectral
  url: rules/clai-rules.yml
- group: design
  href: https://artifacts.apis.io/clai/json-ld/clai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clai-context.jsonld
- group: design
  href: https://artifacts.apis.io/clai/vocabulary/clai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clai/data-model/clai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clai-data-model.yml
- group: design
  href: https://artifacts.apis.io/clai/conformance/clai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clai/llms/clai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clai-llms.txt
- group: agent
  href: https://artifacts.apis.io/clai/well-known/clai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clai-well-known.yml
- group: other
  href: https://artifacts.apis.io/clai/hosts/clai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clai-hosts.yml
- group: other
  href: https://artifacts.apis.io/clai/vendors/clai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goclai.com/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goclai.com/
- group: auth
  title: ''
  type: Security
  url: https://goclai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goclai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://goclai.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://goclai.com/team/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://goclai.com/developer
- group: company
  title: ''
  type: Blog
  url: https://goclai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://goclai.com/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.goclai.com/
- group: auth
  href: https://artifacts.apis.io/clai/security/clai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clai/security/clai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goclai.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.goclai.com/mcp
  - status: 200
    url: https://goclai.com/
  reason: partner-login
  state: gated
created: '2026-12-14'
description: Clai is an AI‑powered deal assistant that streamlines contracts, eSignatures, payments, compliance and follow‑ups. It unifies every stage of a deal—from the first conversation to closing—into a single workspace, helping teams negotiate, execute and manage agreements efficiently.
image: https://goclai.com/og/home.png?v=20260920-ai-deal-assistant
json_schemas:
- name: GetApiV1KeyResponse
  property_count: 6
  slug: clai-get-api-v1-key-response
- name: GetApiV1OrgsOrg2Abc123DealsResponse
  property_count: 3
  slug: clai-get-api-v1-orgs-org2-abc123-deals-response
- name: GetApiV1OrgsOrg2Abc123Deals550E8400E29B41D4A716446655440010P
  property_count: 3
  slug: clai-get-api-v1-orgs-org2-abc123-deals550-e8400-e29-b41-d4-a716446655440010-p
- name: GetApiV1OrgsOrg2Abc123Deals550E8400E29B41D4A716446655440010R
  property_count: 16
  slug: clai-get-api-v1-orgs-org2-abc123-deals550-e8400-e29-b41-d4-a716446655440010-r
- name: GetApiV1OrgsOrg2Abc123DocumentUploads550E8400E29B41D4A716446
  property_count: 15
  slug: clai-get-api-v1-orgs-org2-abc123-document-uploads550-e8400-e29-b41-d4-a716446
- name: GetApiV1OrgsOrg2Abc123TasksResponse
  property_count: 3
  slug: clai-get-api-v1-orgs-org2-abc123-tasks-response
jsonld:
- class_count: 8
  name: Clai Context
  property_count: 42
  slug: clai-context
layout: provider
modified: '2026-12-14'
name: Clai
nav: Providers
network: true
overview: 'Clai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Deal Assistant, Contracts, E-Signature, and Payments.


  The Clai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clai''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Clai Plans Pricing
  plan_count: 4
  slug: clai-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Clai API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: clai-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.48
      facet: regulatory
      mean: 19.5
      score: 29.4
      weight: 0.15
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 37.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clai Domain Security
  slug: clai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clai Vulnerability Disclosure
  slug: clai-vulnerability-disclosure
  summary_line: no policy recorded
slug: clai
tags:
- Artificial Intelligence
- Deal Assistant
- Contracts
- E-Signature
- Payments
- Compliance
website: https://goclai.com/
---

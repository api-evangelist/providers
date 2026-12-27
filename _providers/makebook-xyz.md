---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned fulfillment decisions. Monetary values are integer minor units. A decision states eligibility. The customer controls payment execution.
  name: MakeBook API Platform
  slug: makebook-api-platform
- baseURL: https://api.makebook.xyz
  baseurl_source: declared
  description: Versioned fulfillment decisions. Monetary values are integer minor units. A decision states eligibility. The customer controls payment execution.
  name: MakeBook API Platform API
  slug: makebook-api-platform-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/makebook-xyz/rules/makebook-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/makebook-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/makebook-xyz/json-ld/makebook-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/makebook-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/makebook-xyz/vocabulary/makebook-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/makebook-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/makebook-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/makebook-xyz/data-model/makebook-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/makebook-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/makebook-xyz/conventions/makebook-xyz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/makebook-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/makebook-xyz/conventions/makebook-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makebook-xyz-conventions.yml
- group: auth
  href: https://artifacts.apis.io/makebook-xyz/authentication/makebook-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makebook-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/makebook-xyz/errors/makebook-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/makebook-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/makebook-xyz/conformance/makebook-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makebook-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/makebook-xyz/llms/makebook-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makebook-xyz-llms.txt
- group: auth
  href: https://artifacts.apis.io/makebook-xyz/well-known/makebook-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/makebook-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/makebook-xyz/well-known/makebook-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makebook-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/makebook-xyz/hosts/makebook-xyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makebook-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/makebook-xyz/vendors/makebook-xyz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makebook-xyz-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://makebook.xyz/security/
- group: auth
  href: https://artifacts.apis.io/makebook-xyz/security/makebook-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/makebook-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makebook-xyz/security/makebook-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makebook-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makebook.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://makebook.xyz/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://makebook.xyz/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://makebook.xyz/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://makebook.xyz/start/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makebook.xyz/privacy/
created: '2026-12-20'
description: MakeBook provides a fulfilment credit layer for global commerce that holds payment until a predefined promise—such as an inspection or delivery—is confirmed. It connects payment companies, marketplaces, inspection firms, buyers and sellers, allowing funds to be released only after signed decisions verify that conditions are met.
image: https://makebook.xyz/img/og/home.en.jpg?v=05efc460
json_schemas:
- name: Decision
  property_count: 17
  slug: makebook-xyz-decision
- name: SignedDecision
  property_count: 6
  slug: makebook-xyz-signed-decision
jsonld:
- class_count: 3
  name: Makebook Xyz Context
  property_count: 21
  slug: makebook-xyz-context
layout: provider
modified: '2026-12-20'
name: MakeBook
nav: Providers
network: true
overview: 'MakeBook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API Platform API, and 1 more. Tagged areas include Payments, Marketplace, Inspection, AI Agents, and Fulfilment credit.


  The MakeBook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MakeBook''s developer surface includes authentication, documentation, API reference, getting-started guide, and 20 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: MakeBook API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 11
  slug: makebook-xyz-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.09
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MakeBook Authentication
  slug: makebook-xyz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MakeBook Domain Security
  slug: makebook-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: MakeBook Vulnerability Disclosure
  slug: makebook-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: propose-enterprise-agreement
  slug: makebook-xyz-propose-enterprise-agreement
  url: https://artifacts.apis.io/makebook-xyz/skills/makebook-xyz-propose-enterprise-agreement.md
slug: makebook-xyz
tags:
- Payments
- Marketplace
- Inspection
- AI Agents
- Fulfilment credit
- Commerce
website: https://makebook.xyz/
---

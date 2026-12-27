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
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CollectWise API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: CollectWise API
  slug: collectwise-api
artifact_total: 11
asyncapis:
- description: ''
  name: Collectwise Webhooks
  slug: collectwise-webhooks
common:
- group: other
  href: https://artifacts.apis.io/collectwise/vendors/collectwise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collectwise-vendors.yml
- group: design
  href: https://artifacts.apis.io/collectwise/rules/collectwise-rules.yml
  title: ''
  type: Spectral
  url: rules/collectwise-rules.yml
- group: design
  href: https://artifacts.apis.io/collectwise/json-ld/collectwise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/collectwise-context.jsonld
- group: design
  href: https://artifacts.apis.io/collectwise/vocabulary/collectwise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/collectwise-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/collectwise/asyncapi/collectwise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/collectwise-webhooks.yml
- group: design
  href: https://artifacts.apis.io/collectwise/data-model/collectwise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/collectwise-data-model.yml
- group: design
  href: https://artifacts.apis.io/collectwise/conformance/collectwise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collectwise-conformance.yml
- group: agent
  href: https://artifacts.apis.io/collectwise/llms/collectwise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collectwise-llms.txt
- group: other
  href: https://artifacts.apis.io/collectwise/a2a/collectwise-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/collectwise-a2a.yml
- group: agent
  href: https://artifacts.apis.io/collectwise/well-known/collectwise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collectwise-well-known.yml
- group: other
  href: https://artifacts.apis.io/collectwise/hosts/collectwise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collectwise-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://collectwise.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collectwise.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.collectwise.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.collectwise.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/collectwise/security/collectwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collectwise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collectwise.com/
coverage:
  checked: '2026-12-14'
  detail: The developer docs page returns a JavaScript shell with no machine‑readable spec.
  evidence:
  - status: 404
    url: https://collectwise.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: CollectWise is the leading AI agent platform for the debt collection industry, automating phone calls and critical workflows to increase recovery rates, reduce operational costs, and maintain compliance. The platform leverages advanced natural language processing and machine learning to engage debtors, schedule callbacks, and provide real-time analytics for collection agencies. By integrating with existing CRM and payment systems, CollectWise streamlines the entire debt recovery process while ensuring data security and regulatory adherence.
image: https://framerusercontent.com/images/EZSK03O4ddbVrvBMGlJNrfcxE.png
json_schemas:
- name: PostDebtorRequest
  property_count: 26
  slug: collectwise-post-debtor-request
- name: PostDebtorResponse
  property_count: 27
  slug: collectwise-post-debtor-response
- name: PostRpccallRequest
  property_count: 12
  slug: collectwise-post-rpccall-request
- name: PostRpccallResponse
  property_count: 4
  slug: collectwise-post-rpccall-response
- name: PostTextSendRequest
  property_count: 6
  slug: collectwise-post-text-send-request
- name: PostTextSendResponse
  property_count: 3
  slug: collectwise-post-text-send-response
jsonld:
- class_count: 7
  name: Collectwise Context
  property_count: 44
  slug: collectwise-context
layout: provider
modified: '2026-12-14'
name: CollectWise
nav: Providers
network: true
overview: 'CollectWise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Debt Collection, Automation, and Software-as-a-Service.


  The CollectWise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CollectWise''s developer surface includes support, documentation, API reference, and 14 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: CollectWise API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: collectwise-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 15.1
      score: 10.3
      weight: 0.15
    base: 23.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 23.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CollectWise Domain Security
  slug: collectwise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: collectwise
tags:
- Finance
- Artificial Intelligence
- Debt Collection
- Automation
- Software-as-a-Service
website: https://collectwise.com/
---

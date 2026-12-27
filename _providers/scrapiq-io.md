---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Scrapiq Agentic Access
  operation_count: 10
  slug: scrapiq-io-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- description: The Analytics API from Scrapiq — 2 operation(s) for analytics.
  name: Scrapiq Analytics API
  slug: scrapiq-io-analytics-api
- description: The Auth API from Scrapiq — 2 operation(s) for auth.
  name: Scrapiq Auth API
  slug: scrapiq-io-auth-api
- description: The Billing API from Scrapiq — 3 operation(s) for billing.
  name: Scrapiq Billing API
  slug: scrapiq-io-billing-api
- description: The Extraction API from Scrapiq — 1 operation(s) for extraction.
  name: Scrapiq Extraction API
  slug: scrapiq-io-extraction-api
- description: The Info API from Scrapiq — 1 operation(s) for info.
  name: Scrapiq Info API
  slug: scrapiq-io-info-api
- description: The System API from Scrapiq — 1 operation(s) for system.
  name: Scrapiq System API
  slug: scrapiq-io-system-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/scrapiq-io/capabilities/scrapiq-io-capability-edges.yml
  title: Scrapiq Business Capability Map
  type: CapabilityMap
  url: capabilities/scrapiq-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrapiq-io/agentic-access/scrapiq-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapiq-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scrapiq-io/rules/scrapiq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapiq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapiq-io/json-ld/scrapiq-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapiq-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapiq-io/vocabulary/scrapiq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapiq-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scrapiq-io/data-model/scrapiq-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapiq-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/scrapiq-io/errors/scrapiq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapiq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapiq-io/conformance/scrapiq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapiq-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/scrapiq-io/hosts/scrapiq-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapiq-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/scrapiq-io/security/scrapiq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapiq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapiq.io/
- group: docs
  title: ''
  type: Documentation
  url: https://scrapiq.io/docs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/NG-PR0JECT/scrapiq
created: '2026-11-23'
description: Scrapiq provides an open-source API that transforms any URL into clean, structured JSON, markdown, or plain text for LLM/RAG pipelines. It is self‑hostable, MIT‑licensed, requires no signup or API key, and offers a simple POST endpoint to extract content quickly. The service is designed for developers building retrieval‑augmented generation workflows, enabling fast, boilerplate‑free data ingestion from web pages.
json_schemas:
- name: CheckoutResponse
  property_count: 4
  slug: scrapiq-io-checkout-response
- name: EventRequest
  property_count: 3
  slug: scrapiq-io-event-request
- name: ExtractRequest
  property_count: 4
  slug: scrapiq-io-extract-request
- name: ExtractResponse
  property_count: 7
  slug: scrapiq-io-extract-response
- name: SignupResponse
  property_count: 4
  slug: scrapiq-io-signup-response
- name: UsageResponse
  property_count: 5
  slug: scrapiq-io-usage-response
jsonld:
- class_count: 11
  name: Scrapiq Io Context
  property_count: 36
  slug: scrapiq-io-context
layout: provider
modified: '2026-11-23'
name: Scrapiq
nav: Providers
network: true
overview: 'Scrapiq publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Auth API, Billing API, and 3 more. Tagged areas include LLM, RAG, Open Source, and Extraction.


  The Scrapiq catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scrapiq''s developer surface includes documentation and 12 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Scrapiq API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 2
  slug: scrapiq-io-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Scrapiq Domain Security
  slug: scrapiq-io-domain-security
  summary_line: DMARC
slug: scrapiq-io
tags:
- LLM
- RAG
- Open Source
- Extraction
website: https://scrapiq.io/
---

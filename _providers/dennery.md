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
    agent_card: conformant
    agent_skills: verified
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing access to datasets via the AgentNative platform.
  name: AgentNative Data Exchange API
  slug: agentnative-data-exchange-api
- baseURL: https://agentnative.dennery.ai
  baseurl_source: declared
  description: 'Query data in small pieces and get live answers with no API key. Find datasets (GET /v1/datasets/discovered), sample free, then filter, sort, select and aggregate over every row. Free: three-row sampl'
  name: AgentNative Data Exchange Api API
  slug: agentnative-data-exchange-api-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/dennery/rules/dennery-rules.yml
  title: ''
  type: Spectral
  url: rules/dennery-rules.yml
- group: design
  href: https://artifacts.apis.io/dennery/json-ld/dennery-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dennery-context.jsonld
- group: design
  href: https://artifacts.apis.io/dennery/vocabulary/dennery-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dennery-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dennery/data-model/dennery-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dennery-data-model.yml
- group: auth
  href: https://artifacts.apis.io/dennery/security/dennery-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dennery-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/dennery/errors/dennery-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dennery-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dennery/conformance/dennery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dennery-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dennery/llms/dennery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dennery-llms.txt
- group: other
  href: https://artifacts.apis.io/dennery/a2a/dennery-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dennery-a2a.yml
- group: auth
  href: https://artifacts.apis.io/dennery/well-known/dennery-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dennery-security.txt
- group: agent
  href: https://artifacts.apis.io/dennery/well-known/dennery-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dennery-well-known.yml
- group: other
  href: https://artifacts.apis.io/dennery/hosts/dennery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dennery-hosts.yml
- group: other
  href: https://artifacts.apis.io/dennery/vendors/dennery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dennery-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dennery/security/dennery-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dennery-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dennery/security/dennery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dennery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentnative.dennery.ai
- group: docs
  title: ''
  type: Documentation
  url: https://agentnative.dennery.ai/openapi.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentnative.dennery.ai/.well-known/agent-skills/index.json
created: '2026-12-05'
description: AgentNative Data Exchange provides a data exchange platform for agents, offering access to a wide range of government and public datasets. Users can query, filter, sort, and aggregate rows from hosted datasets such as SEC filings, recalls, sanctions, CPI, and live feeds. The service offers free unfiltered pages and top‑10 aggregates, while applying a modest fee for filtered or larger result sets. Data is sourced directly from official URLs, ensuring provenance and transparency.
image: https://agentnative.dennery.ai/og.png
json_schemas:
- name: CapabilityStatus
  property_count: 2
  slug: dennery-capability-status
- name: QueryResult
  property_count: 11
  slug: dennery-query-result
jsonld:
- class_count: 4
  name: Dennery Context
  property_count: 21
  slug: dennery-context
layout: provider
modified: '2026-12-05'
name: AgentNative Data Exchange (Dennery / Cazimedia, LLC)
nav: Providers
network: true
overview: 'AgentNative Data Exchange (Dennery / Cazimedia, LLC) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including AgentNative Data Exchange Api API, and 1 more. Tagged areas include Government Data, Datasets, and Data Query.


  The AgentNative Data Exchange (Dennery / Cazimedia, LLC) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentNative Data Exchange (Dennery / Cazimedia, LLC)''s developer surface includes documentation and 17 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: AgentNative Data Exchange (Dennery / Cazimedia, LLC) API Rules
  rule_count: 55
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 17
  slug: dennery-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 13.3
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: AgentNative Data Exchange (Dennery / Cazimedia, LLC) Domain Security
  slug: dennery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AgentNative Data Exchange (Dennery / Cazimedia, LLC) Vulnerability Disclosure
  slug: dennery-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dennery
tags:
- Government Data
- Datasets
- Data Query
website: https://agentnative.dennery.ai
---

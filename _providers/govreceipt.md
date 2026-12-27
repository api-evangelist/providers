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
    agentic_access: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: GovReceipt Agentic Access
  operation_count: 5
  slug: govreceipt-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://govreceipt.llarsen550.chatgpt.site
  baseurl_source: declared
  description: The Answers API from GovReceipt, for answers.
  name: GovReceipt Answers API
  slug: govreceipt-answers-api
- baseURL: https://govreceipt.llarsen550.chatgpt.site
  baseurl_source: declared
  description: The Catalog API from GovReceipt, for catalog.
  name: GovReceipt Catalog API
  slug: govreceipt-catalog-api
- baseURL: https://govreceipt.llarsen550.chatgpt.site
  baseurl_source: declared
  description: The Interest API from GovReceipt, for interest.
  name: GovReceipt Interest API
  slug: govreceipt-interest-api
- baseURL: https://govreceipt.llarsen550.chatgpt.site
  baseurl_source: declared
  description: The Sample API from GovReceipt, for sample.
  name: GovReceipt Sample API
  slug: govreceipt-sample-api
- baseURL: https://govreceipt.llarsen550.chatgpt.site
  baseurl_source: declared
  description: The Status API from GovReceipt, for status.
  name: GovReceipt Status API
  slug: govreceipt-status-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/govreceipt/agentic-access/govreceipt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/govreceipt-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/govreceipt/plans/govreceipt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govreceipt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/govreceipt/rules/govreceipt-rules.yml
  title: ''
  type: Spectral
  url: rules/govreceipt-rules.yml
- group: design
  href: https://artifacts.apis.io/govreceipt/json-ld/govreceipt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/govreceipt-context.jsonld
- group: design
  href: https://artifacts.apis.io/govreceipt/vocabulary/govreceipt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govreceipt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/govreceipt/data-model/govreceipt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govreceipt-data-model.yml
- group: design
  href: https://artifacts.apis.io/govreceipt/errors/govreceipt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/govreceipt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/govreceipt/conformance/govreceipt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govreceipt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/govreceipt/llms/govreceipt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govreceipt-llms.txt
- group: other
  href: https://artifacts.apis.io/govreceipt/hosts/govreceipt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govreceipt-hosts.yml
- group: other
  href: https://artifacts.apis.io/govreceipt/vendors/govreceipt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govreceipt-vendors.yml
- group: auth
  href: https://artifacts.apis.io/govreceipt/security/govreceipt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govreceipt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govreceipt.llarsen550.chatgpt.site
- group: docs
  title: ''
  type: Documentation
  url: https://govreceipt.llarsen550.chatgpt.site/llms.txt
created: '2026-12-11'
description: 'GovReceipt publishes source-linked receipts for historical ENS (Ethereum Name Service) DAO governance votes: each receipt gives a proposal''s outcome, for/against/abstain vote totals, a plain-English summary of the change and a link to the source, in a single JSON response designed for AI agents. The proposal catalog and one sample receipt are free; other lookups are priced in USDC on Base through the x402 v2 payment protocol.'
json_schemas:
- name: Receipt
  property_count: 10
  slug: govreceipt-receipt
jsonld:
- class_count: 1
  name: Govreceipt Context
  property_count: 10
  slug: govreceipt-context
layout: provider
modified: '2026-12-11'
name: GovReceipt
nav: Providers
network: true
overview: 'GovReceipt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Answers API, Catalog API, Interest API, and 2 more. Tagged areas include Company, Governance, DAO, ENS, and Web3.


  The GovReceipt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GovReceipt''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: GovReceipt Plans Pricing
  plan_count: 2
  slug: govreceipt-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: GovReceipt API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: govreceipt-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.37
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.2
    catalog_earned_first_party: 8.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.8
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: GovReceipt Domain Security
  slug: govreceipt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: govreceipt
tags:
- Company
- Governance
- DAO
- ENS
- Web3
- x402
- Agents
website: https://govreceipt.llarsen550.chatgpt.site
---

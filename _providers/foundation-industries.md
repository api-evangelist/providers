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
    pagination_ratio: false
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
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Foundation Industries Agentic Access
  operation_count: 29
  slug: foundation-industries-agentic-access
  summary_line: 29 operations · 15 acting
api_count: 1
apis:
- description: The Buyer DFM Discussions API from Foundation Industries, for buyer dfm discussions.
  name: Foundation Industries Buyer DFM Discussions API
  slug: foundation-industries-buyer-dfm-discussions-api
- description: The Buyer Files API from Foundation Industries, for buyer files.
  name: Foundation Industries Buyer Files API
  slug: foundation-industries-buyer-files-api
- description: The Buyer Materials API from Foundation Industries, for buyer materials.
  name: Foundation Industries Buyer Materials API
  slug: foundation-industries-buyer-materials-api
- description: The Buyer Part Types API from Foundation Industries, for buyer part types.
  name: Foundation Industries Buyer Part Types API
  slug: foundation-industries-buyer-part-types-api
- description: The Buyer Quotes API from Foundation Industries, for buyer quotes.
  name: Foundation Industries Buyer Quotes API
  slug: foundation-industries-buyer-quotes-api
- description: The Buyer RFQs API from Foundation Industries, for buyer rfqs.
  name: Foundation Industries Buyer RFQs API
  slug: foundation-industries-buyer-rfqs-api
- description: The Health API from Foundation Industries, for health.
  name: Foundation Industries Health API
  slug: foundation-industries-health-api
- description: The Supplier API from Foundation Industries, for supplier.
  name: Foundation Industries Supplier API
  slug: foundation-industries-supplier-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/foundation-industries/vendors/foundation-industries-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foundation-industries-vendors.yml
- group: agent
  href: https://artifacts.apis.io/foundation-industries/agentic-access/foundation-industries-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foundation-industries-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/foundation-industries/rules/foundation-industries-rules.yml
  title: ''
  type: Spectral
  url: rules/foundation-industries-rules.yml
- group: design
  href: https://artifacts.apis.io/foundation-industries/json-ld/foundation-industries-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foundation-industries-context.jsonld
- group: design
  href: https://artifacts.apis.io/foundation-industries/vocabulary/foundation-industries-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foundation-industries-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foundation-industries/data-model/foundation-industries-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foundation-industries-data-model.yml
- group: design
  href: https://artifacts.apis.io/foundation-industries/errors/foundation-industries-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/foundation-industries-problem-types.yml
- group: design
  href: https://artifacts.apis.io/foundation-industries/conformance/foundation-industries-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foundation-industries-conformance.yml
- group: other
  href: https://artifacts.apis.io/foundation-industries/hosts/foundation-industries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foundation-industries-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.foundation-industries.com/
- group: auth
  href: https://artifacts.apis.io/foundation-industries/security/foundation-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundation-industries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foundation-industries.com/
created: '2026-12-16'
description: Foundation Industries is a domestic manufacturing partner for frontier hardware companies building the future. They specialize in CNC machining, rapid prototyping, and low‑volume production, offering end‑to‑end services from design validation to final assembly. Backed by Y‑Combinator, the company focuses on high‑precision, low‑cost manufacturing for innovative hardware startups and established firms alike, emphasizing quality, speed, and collaborative engineering support.
image: https://framerusercontent.com/images/6xpDqBEuOFsv9CPQ3Ih8IlwUQE.png
json_schemas:
- name: CreateRFQRequest
  property_count: 8
  slug: foundation-industries-create-rfqrequest
- name: QuoteDetail
  property_count: 10
  slug: foundation-industries-quote-detail
- name: QuoteLineItemDetail
  property_count: 14
  slug: foundation-industries-quote-line-item-detail
- name: RFQ
  property_count: 9
  slug: foundation-industries-rfq
- name: RFQSummary
  property_count: 10
  slug: foundation-industries-rfqsummary
- name: SupplierRfqSummary
  property_count: 12
  slug: foundation-industries-supplier-rfq-summary
jsonld:
- class_count: 44
  name: Foundation Industries Context
  property_count: 104
  slug: foundation-industries-context
layout: provider
modified: '2026-12-16'
name: Foundation Industries
nav: Providers
network: true
overview: 'Foundation Industries publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Buyer DFM Discussions API, Buyer Files API, Buyer Materials API, and 5 more. Tagged areas include Manufacturing, CNC, Prototyping, Hardware, and Y Combinator.


  The Foundation Industries catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Foundation Industries API Rules
  rule_count: 39
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 5
  slug: foundation-industries-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.75
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.6
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 22.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Foundation Industries Domain Security
  slug: foundation-industries-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foundation-industries
tags:
- Manufacturing
- CNC
- Prototyping
- Hardware
- Y Combinator
website: https://www.foundation-industries.com/
---

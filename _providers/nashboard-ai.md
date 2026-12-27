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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Nashboard Agentic Access
  operation_count: 19
  slug: nashboard-ai-agentic-access
  summary_line: 19 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.nashboard.ai
  baseurl_source: declared
  description: Feed the merchant-correction learning corpus.
  name: Nashboard Flywheel API
  slug: nashboard-ai-flywheel-api
- baseURL: https://api.nashboard.ai
  baseurl_source: declared
  description: Self-service API key lifecycle.
  name: Nashboard Key Management API
  slug: nashboard-ai-key-management-api
- baseURL: https://api.nashboard.ai
  baseurl_source: declared
  description: Normalize raw bank descriptors to merchant identity, category, and hierarchy.
  name: Nashboard Merchant Enrichment API
  slug: nashboard-ai-merchant-enrichment-api
- baseURL: https://api.nashboard.ai
  baseurl_source: declared
  description: Unauthenticated public endpoints.
  name: Nashboard Public API
  slug: nashboard-ai-public-api
- baseURL: https://api.nashboard.ai
  baseurl_source: declared
  description: Upload and parse receipt images.
  name: Nashboard Receipt OCR API
  slug: nashboard-ai-receipt-ocr-api
- baseURL: https://api.nashboard.ai
  baseurl_source: declared
  description: Account signup and management.
  name: Nashboard Self Serve API
  slug: nashboard-ai-self-serve-api
- baseURL: https://api.nashboard.ai
  baseurl_source: declared
  description: Billing usage and SLA history.
  name: Nashboard Usage & SLA API
  slug: nashboard-ai-usage-sla-api
- baseURL: https://api.nashboard.ai
  baseurl_source: declared
  description: Push delivery for async OCR results.
  name: Nashboard Webhooks API
  slug: nashboard-ai-webhooks-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/nashboard-ai/capabilities/nashboard-ai-capability-edges.yml
  title: Nashboard Business Capability Map
  type: CapabilityMap
  url: capabilities/nashboard-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nashboard-ai/agentic-access/nashboard-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nashboard-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nashboard-ai/rules/nashboard-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nashboard-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nashboard-ai/json-ld/nashboard-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nashboard-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nashboard-ai/vocabulary/nashboard-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nashboard-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nashboard-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nashboard-ai/data-model/nashboard-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nashboard-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/nashboard-ai/conventions/nashboard-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nashboard-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/nashboard-ai/conventions/nashboard-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nashboard-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/nashboard-ai/errors/nashboard-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nashboard-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nashboard-ai/conformance/nashboard-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nashboard-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nashboard-ai/llms/nashboard-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nashboard-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nashboard-ai/hosts/nashboard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nashboard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nashboard-ai/vendors/nashboard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nashboard-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nashboard-ai/authentication/nashboard-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nashboard-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nashboard-ai/security/nashboard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nashboard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nashboard.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://nashboard.ai/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nashboard.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nashboard.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://nashboard.ai/contact
created: '2026-11-19'
description: Nashboard is a privacy‑first money tracker for iPhone that lets users type or dictate expenses, which AI then turns into booked transactions. The service offers offline entry, automatic categorisation, and supports multiple accounts and currencies. It provides free core features with optional paid plans for voice entry and advanced AI insights, and includes detailed documentation on getting started, plans, billing, privacy, data export, and deletion.
json_schemas:
- name: BulkEnrichResponse
  property_count: 2
  slug: nashboard-ai-bulk-enrich-response
- name: EnrichResponse
  property_count: 16
  slug: nashboard-ai-enrich-response
- name: ReceiptDetail
  property_count: 20
  slug: nashboard-ai-receipt-detail
- name: SlaResponse
  property_count: 1
  slug: nashboard-ai-sla-response
- name: TransactionInput
  property_count: 6
  slug: nashboard-ai-transaction-input
- name: UsageResponse
  property_count: 6
  slug: nashboard-ai-usage-response
jsonld:
- class_count: 22
  name: Nashboard Ai Context
  property_count: 80
  slug: nashboard-ai-context
layout: provider
modified: '2026-11-19'
name: Nashboard
nav: Providers
network: true
overview: 'Nashboard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Flywheel API, Key Management API, Merchant Enrichment API, and 5 more. Tagged areas include Finance, Personal Finance, iOS, Artificial Intelligence, and Privacy.


  The Nashboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nashboard''s developer surface includes authentication, documentation, support, and 18 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Nashboard API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 6
  slug: nashboard-ai-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.24
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 25.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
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
    score: 0.0
security:
- kind: authentication
  name: Nashboard Authentication
  slug: nashboard-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Nashboard Domain Security
  slug: nashboard-ai-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: nashboard-ai-merchant-enrichment
  slug: nashboard-ai-merchant-enrichment
  url: https://artifacts.apis.io/nashboard-ai/skills/nashboard-ai-merchant-enrichment.md
- name: nashboard-ai-upload-receipt-and-retrieve
  slug: nashboard-ai-upload-receipt-and-retrieve
  url: https://artifacts.apis.io/nashboard-ai/skills/nashboard-ai-upload-receipt-and-retrieve.md
slug: nashboard-ai
tags:
- Finance
- Personal Finance
- iOS
- Artificial Intelligence
- Privacy
website: https://nashboard.ai/
---

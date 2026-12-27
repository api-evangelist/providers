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
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: IoMarkets provides a demo checkout platform for AI agents on the Algorand blockchain, enabling real‑world transactions such as mobile airtime, data top‑ups, and travel eSIMs.
  name: IoMarkets API
  slug: iomarkets-api
- description: 'IoMarkets API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: IoMarkets API
  slug: iomarkets-app-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/iomarkets-app/capabilities/iomarkets-app-capability-edges.yml
  title: IoMarkets Business Capability Map
  type: CapabilityMap
  url: capabilities/iomarkets-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/iomarkets-app/rules/iomarkets-app-rules.yml
  title: ''
  type: Spectral
  url: rules/iomarkets-app-rules.yml
- group: design
  href: https://artifacts.apis.io/iomarkets-app/json-ld/iomarkets-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iomarkets-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/iomarkets-app/vocabulary/iomarkets-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iomarkets-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iomarkets-app/data-model/iomarkets-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iomarkets-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/iomarkets-app/errors/iomarkets-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iomarkets-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/iomarkets-app/conformance/iomarkets-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iomarkets-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iomarkets-app/llms/iomarkets-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iomarkets-app-llms.txt
- group: other
  href: https://artifacts.apis.io/iomarkets-app/a2a/iomarkets-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/iomarkets-app-a2a.yml
- group: other
  href: https://artifacts.apis.io/iomarkets-app/hosts/iomarkets-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iomarkets-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/iomarkets-app/security/iomarkets-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iomarkets-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iomarkets.app/
- group: other
  title: ''
  type: Organization
  url: https://iomarkets.org
coverage:
  checked: '2026-11-12'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://iomarkets.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: IoMarkets provides a demo checkout platform for AI agents on the Algorand blockchain, enabling real‑world transactions such as mobile airtime, data top‑ups, and travel eSIMs. Payments are processed in USDC via the x402 protocol, with a settle‑first, deliver‑second model and on‑chain refunds and signed receipts. The service is part of the IoMarkets® ecosystem and showcases how AI agents can interact with financial services in a secure, transparent manner.
image: https://iomarkets.app/brand/logo-og.png
json_schemas:
- name: GetV1LedgerResponse
  property_count: 5
  slug: iomarkets-app-get-v1-ledger-response
- name: GetV1OrdersResponse
  property_count: 4
  slug: iomarkets-app-get-v1-orders-response
- name: PostV1OrdersResponse
  property_count: 3
  slug: iomarkets-app-post-v1-orders-response
- name: PostV1VerifyResponse
  property_count: 3
  slug: iomarkets-app-post-v1-verify-response
- name: PostV1VouchersQuoteRequest
  property_count: 3
  slug: iomarkets-app-post-v1-vouchers-quote-request
- name: PostV1VouchersQuoteResponse
  property_count: 6
  slug: iomarkets-app-post-v1-vouchers-quote-response
jsonld:
- class_count: 16
  name: Iomarkets App Context
  property_count: 33
  slug: iomarkets-app-context
layout: provider
modified: '2026-11-12'
name: IoMarkets
nav: Providers
network: true
overview: 'IoMarkets is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Blockchain, Artificial Intelligence, and Payments.


  The IoMarkets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: IoMarkets API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: iomarkets-app-rules
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 19.5
      score: 6.8
      weight: 0.15
    base: 15.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iomarkets-app/iomarkets-app-2026-12-08T221137.png
security:
- kind: domain-security
  name: IoMarkets Domain Security
  slug: iomarkets-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iomarkets-app
tags:
- Company
- Fintech
- Blockchain
- Artificial Intelligence
- Payments
website: https://iomarkets.app/
---

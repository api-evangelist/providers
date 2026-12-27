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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/grasshopper-bank/llms/grasshopper-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grasshopper-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/grasshopper-bank/hosts/grasshopper-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grasshopper-bank-hosts.yml
- group: auth
  href: https://artifacts.apis.io/grasshopper-bank/security/grasshopper-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grasshopper-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grasshopperbank.com/
coverage:
  checked: '2026-12-03'
  detail: Landing page returns 403 and provides no machine‑readable documentation.
  evidence:
  - status: 403
    url: https://www.grasshopperbank.com/lander
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Grasshopper Bank is a digital‑banking platform offering API‑driven financial services, including account creation, payments, and savings products. The company provides a modern banking experience for developers and businesses, with a focus on seamless integration, security, and compliance. Through its public APIs, developers can embed banking features directly into applications, enabling real‑time transactions, balance checks, and financial data access. Grasshopper Bank aims to simplify financial operations for fintech innovators and enterprises alike.
json_schemas:
- name: PostAchRequest
  property_count: 5
  slug: grasshopper-bank-post-ach-request
- name: PostBillpayPaymentRequest
  property_count: 4
  slug: grasshopper-bank-post-billpay-payment-request
- name: PostCheckDepositRequest
  property_count: 6
  slug: grasshopper-bank-post-check-deposit-request
jsonld:
- class_count: 3
  name: Grasshopper Bank Context
  property_count: 10
  slug: grasshopper-bank-context
layout: provider
modified: '2026-12-02'
name: Grasshopper Bank
nav: Providers
network: true
overview: 'Grasshopper Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Fintech, Digital Bank, Payments, and Savings.


  The Grasshopper Bank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Grasshopper Bank API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: grasshopper-bank-rules
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 20.4
      score: 4.7
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 14.7
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grasshopper-bank/grasshopper-bank-2026-12-08T213137.png
security:
- kind: domain-security
  name: Grasshopper Bank Domain Security
  slug: grasshopper-bank-domain-security
  summary_line: TLSv1.3
slug: grasshopper-bank
tags:
- Banking
- Fintech
- Digital Bank
- Payments
- Savings
website: https://www.grasshopperbank.com/
---

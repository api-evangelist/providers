---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/scenario-x-global-holding-pte-ltd/security/scenario-x-global-holding-pte-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scenario-x-global-holding-pte-ltd-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/scenario-x-global-holding-pte-ltd/llms/scenario-x-global-holding-pte-ltd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scenario-x-global-holding-pte-ltd-llms.txt
- group: company
  title: ''
  type: Website
  url: https://scenario-x.ai
- group: company
  title: ''
  type: Blog
  url: https://scenario-x.ai/articles/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scenario-x.ai/privacy-policy/
- group: other
  href: https://artifacts.apis.io/scenario-x-global-holding-pte-ltd/privacy/scenario-x-global-holding-pte-ltd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scenario-x-global-holding-pte-ltd-privacy-policy.yml
created: '2026-07-17'
description: SCENARIO-X GLOBAL HOLDING PTE. LTD. (Scenario X) is a financial-technology company building an AI- and quantum-computing-powered platform for financial risk analysis, stress testing, and regulatory reporting. The integrated platform is organized into four modules — Scenario (adverse market-condition design), PPNR (Pre-Provision Net Revenue projection), Risk (market, counterparty, credit, and operational risk), and Console (financial-data aggregation) — plus a quantum-computing offering for predictive financial modeling. It serves banks, insurers, family offices, independent wealth managers, and commodity traders. Surfaced as a portfolio company of 500 Global and tracked in the API Evangelist network; no public API or developer surface has been found to date.
image: https://scenario-x.ai/wp-content/uploads/2024/05/Logo-Stylise.png
layout: provider
modified: '2026-07-21'
name: SCENARIO-X GLOBAL HOLDING
nav: Providers
network: true
overview: 'SCENARIO-X GLOBAL HOLDING is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Risk Management, Stress Testing, and RegTech.


  SCENARIO-X GLOBAL HOLDING''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scenario-x-global-holding-pte-ltd/scenario-x-global-holding-pte-ltd-2026-09-02T154523.png
security:
- kind: domain-security
  name: SCENARIO-X GLOBAL HOLDING Domain Security
  slug: scenario-x-global-holding-pte-ltd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: scenario-x-global-holding-pte-ltd
tags:
- Company
- Financial Services
- Risk Management
- Stress Testing
- RegTech
- Quantum Computing
- Fintech
website: https://scenario-x.ai
---

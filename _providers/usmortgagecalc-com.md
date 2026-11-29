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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/usmortgagecalc-com/security/usmortgagecalc-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usmortgagecalc-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usmortgagecalc-com/security/usmortgagecalc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usmortgagecalc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usmortgagecalc.com/
created: '2026-11-27'
description: US Mortgage Calculator provides free mortgage payment, property tax, and insurance calculators covering all 50 U.S. states. The site offers a REST API and MCP server that expose the same calculation engine, allowing developers to integrate mortgage and tax calculations into applications. Owned by DevScriptify and maintained by founder Chetan Mane of Rajdharma Technologies, the service includes documentation, OpenAPI spec, llms.txt, and example code. It is AI‑agent ready and supports read‑only operations without authentication.
layout: provider
modified: '2026-11-27'
name: US Mortgage Calculator
nav: Providers
network: true
overview: US Mortgage Calculator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Calculator, and Finance.
random_paper: 7
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 5.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.03
  coverage:
    artifact_dirs: 3
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: US Mortgage Calculator Domain Security
  slug: usmortgagecalc-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: US Mortgage Calculator Vulnerability Disclosure
  slug: usmortgagecalc-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usmortgagecalc-com
tags:
- Company
- Mortgage
- Calculator
- Finance
website: https://usmortgagecalc.com/
---

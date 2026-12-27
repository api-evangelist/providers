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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable contract exposing SmartFin tools via MCP JSON-RPC.
  name: SmartFin MCP
  slug: smartfin-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/smartfin-fyi/llms/smartfin-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartfin-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/smartfin-fyi/hosts/smartfin-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartfin-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartfin-fyi/vendors/smartfin-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartfin-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartfin.fyi/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartfin.fyi/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/smartfin-fyi/security/smartfin-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartfin-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartfin.fyi/
created: '2026-11-24'
description: SmartFin provides free financial calculators and stock‑history tools. It offers calculators for compound growth, CAGR, inflation, loan payments, FIRE targets, and savings longevity, as well as stock performance tools that show historical returns and compare two stocks. The service runs calculations on its servers without requiring user accounts, and it does not give personal financial, investment, tax or legal advice.
layout: provider
modified: '2026-11-24'
name: SmartFin
nav: Providers
network: true
overview: 'SmartFin is listed with 1 API on the [APIs.io](https://apis.io/) network: MCP. Tagged areas include Finance, Tools, Calculators, Stocks, and Free.'
random_paper: 1
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SmartFin Domain Security
  slug: smartfin-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartfin-fyi
tags:
- Finance
- Tools
- Calculators
- Stocks
- Free
website: https://smartfin.fyi/
---

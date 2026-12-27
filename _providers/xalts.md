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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.xalts.io/
- group: operate
  title: ''
  type: Support
  url: https://www.xalts.io/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xalts.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xalts.io/terms-conditions
- group: auth
  href: https://artifacts.apis.io/xalts/security/xalts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xalts-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/xalts/well-known/xalts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xalts-well-known.yml
- group: agent
  href: https://artifacts.apis.io/xalts/llms/xalts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xalts-llms.txt
created: '2026-07-17'
description: Xalts (operated by Tokuten Pte Ltd) is an Accel-backed fintech building an AI agent platform for corporate treasury and finance teams — a copilot that automates trade finance operations (guarantees, trade payments, documentary credit and collections), liquidity management, and revenue operations. Task-specific agents learn internal processes and policies and integrate with ERPs, accounting systems, payment processors, and banks through the company's Omni Connect Protocol, which provides multi-bank connectivity via a single API. Xalts does not currently publish a public developer portal or API documentation; its connectivity APIs are offered to enterprise customers.
image: https://framerusercontent.com/images/5ecxxuId1DZSRncE1cHloH4g.png
layout: provider
modified: '2026-07-21'
name: Xalts
nav: Providers
network: true
overview: 'Xalts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Treasury, Trade Finance, and AI Agents.


  Xalts'' developer surface includes support and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.4
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.9
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xalts/xalts-2026-09-02T171057.png
security:
- kind: domain-security
  name: Xalts Domain Security
  slug: xalts-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xalts
tags:
- Company
- Fintech
- Treasury
- Trade Finance
- AI Agents
- Banking
- Liquidity
website: https://www.xalts.io/
---

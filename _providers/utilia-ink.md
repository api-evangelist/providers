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
- group: agent
  href: https://artifacts.apis.io/utilia-ink/llms/utilia-ink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utilia-ink-llms.txt
- group: other
  href: https://artifacts.apis.io/utilia-ink/hosts/utilia-ink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/utilia-ink-hosts.yml
- group: other
  href: https://artifacts.apis.io/utilia-ink/vendors/utilia-ink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/utilia-ink-vendors.yml
- group: auth
  href: https://artifacts.apis.io/utilia-ink/security/utilia-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utilia-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utilia.ink/
- group: docs
  title: ''
  type: APIReference
  url: https://api.utilia.ink/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utilia.ink/privacy
- group: agent
  title: ''
  type: LLMS
  url: https://utilia.ink/llms.txt
created: '2026-11-27'
description: Utilia provides live Solana priority fee data via a simple API, allowing wallets and agents to retrieve current compute‑unit price quantiles without needing an account or API key. The service offers on‑demand fee samples at $0.002 each, supports transaction priority fee queries, and includes tools such as a PDF converter and integration guides. Utilia operates on the Solana blockchain, delivering real‑time fee information to developers building DeFi and other blockchain applications.
image: https://utilia.ink/opengraph-priority-fees.png
layout: provider
modified: '2026-11-27'
name: Utilia
nav: Providers
network: true
overview: 'Utilia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Solana, Fees, and Cryptocurrency.


  Utilia''s developer surface includes API reference and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Utilia Domain Security
  slug: utilia-ink-domain-security
  summary_line: TLSv1.3 · HSTS
slug: utilia-ink
tags:
- Blockchain
- Solana
- Fees
- Cryptocurrency
website: https://utilia.ink/
---

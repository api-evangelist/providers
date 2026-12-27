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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/niyo/llms/niyo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/niyo-llms.txt
- group: agent
  href: https://artifacts.apis.io/niyo/well-known/niyo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/niyo-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/niyo/hosts/niyo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/niyo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/niyo/security/niyo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/niyo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/niyo/security/niyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niyo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goniyo.com
coverage:
  checked: '2026-12-17'
  detail: No machine‑readable OpenAPI spec found; the API host api.niyo.com returns no spec files and the docs are not publicly available.
  evidence:
  - status: 0
    url: https://api.niyo.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Niyo is a financial technology company offering digital banking solutions and services. The company operates its website at https://www.niyo.com where it provides information about its products, contact details, privacy policy, and business inquiries. Niyo focuses on delivering modern banking experiences through its online platform.
layout: provider
modified: '2026-12-17'
name: Niyo
nav: Providers
network: true
overview: Niyo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Banking, Digital Payments, and Company.
random_paper: 7
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 20.4
      score: 9.0
      weight: 0.15
    base: 6.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Niyo Domain Security
  slug: niyo-domain-security
  summary_line: no transport/DNS hardening detected
- kind: vulnerability-disclosure
  name: Niyo Vulnerability Disclosure
  slug: niyo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: niyo
tags:
- Fintech
- Banking
- Digital Payments
- Company
website: https://goniyo.com
---

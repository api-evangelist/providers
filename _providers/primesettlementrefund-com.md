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
api_count: 1
apis:
- description: Provides information about FTC Prime subscription settlement refunds and eligibility checks.
  name: FTC Prime Settlement API
  slug: ftc-prime-settlement-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/primesettlementrefund-com/llms/primesettlementrefund-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primesettlementrefund-com-llms.txt
- group: other
  href: https://artifacts.apis.io/primesettlementrefund-com/hosts/primesettlementrefund-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/primesettlementrefund-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/primesettlementrefund-com/vendors/primesettlementrefund-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/primesettlementrefund-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/primesettlementrefund-com/security/primesettlementrefund-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primesettlementrefund-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://primesettlementrefund.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://primesettlementrefund.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://primesettlementrefund.com/terms
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI or other machine-readable contract found on the provider's site.
  evidence:
  - status: 404
    url: https://primesettlementrefund.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: FTC Prime Subscription Settlement Checker provides a free online tool to verify the authenticity of FTC Prime subscription settlement refund notices, determine eligibility for Phase 1‑3 payments, and educate users about official settlement channels. The site offers FAQs, eligibility checking, and links to the official administrators, helping consumers avoid scams and understand payout timelines.
image: https://primesettlementrefund.com/og-image.png
layout: provider
modified: '2026-11-21'
name: FTC Prime Subscription Settlement
nav: Providers
network: true
overview: FTC Prime Subscription Settlement is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Consumer Protection, Settlement, Refund, and FTC.
random_paper: 2
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FTC Prime Subscription Settlement Domain Security
  slug: primesettlementrefund-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: primesettlementrefund-com
tags:
- Finance
- Consumer Protection
- Settlement
- Refund
- FTC
website: https://primesettlementrefund.com/
---

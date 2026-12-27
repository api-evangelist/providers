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
  href: https://artifacts.apis.io/payperfax-com/llms/payperfax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payperfax-com-llms.txt
- group: other
  href: https://artifacts.apis.io/payperfax-com/hosts/payperfax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payperfax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/payperfax-com/vendors/payperfax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payperfax-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://payperfax.com/policy/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payperfax.com/policy/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payperfax/
- group: auth
  href: https://artifacts.apis.io/payperfax-com/security/payperfax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payperfax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payperfax.com/
coverage:
  checked: '2026-11-20'
  detail: PayPerFax provides an HTML API reference page but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://payperfax.com/pay-per-fax-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PayPerFax provides an online fax service that lets individuals and businesses send faxes to any fax machine worldwide without creating an account or paying a subscription. Users upload documents in supported formats, preview the fax and cost, pay by credit card or PayPal, and receive confirmation and a copy of the sent fax. The service charges $2.50 for the first three pages and $0.75 for each additional page, with no fees for failed faxes.
image: https://payperfax.com/wp-content/uploads/2025/08/social_default.png
layout: provider
modified: '2026-11-20'
name: PayPerFax
nav: Providers
network: true
overview: PayPerFax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Online Fax, Pay-per-use, Business Services, and International Fax.
random_paper: 20
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 8.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PayPerFax Domain Security
  slug: payperfax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payperfax-com
tags:
- Online Fax
- Pay-per-use
- Business Services
- International Fax
website: https://payperfax.com/
---

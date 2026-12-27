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
api_count: 1
apis:
- description: Saphyre provides AI‑powered infrastructure for finance operations, as described on their website.
  name: Saphyre API
  slug: saphyre-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/saphyre/well-known/saphyre-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saphyre-well-known.yml
- group: other
  href: https://artifacts.apis.io/saphyre/hosts/saphyre-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saphyre-hosts.yml
- group: other
  href: https://artifacts.apis.io/saphyre/vendors/saphyre-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saphyre-vendors.yml
- group: build
  href: https://artifacts.apis.io/saphyre/packages/saphyre-packages.yml
  title: ''
  type: SDKs
  url: packages/saphyre-packages.yml
- group: build
  href: https://artifacts.apis.io/saphyre/packages/saphyre-packages.yml
  title: ''
  type: Packages
  url: packages/saphyre-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saphyre.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saphyre.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.saphyre.com/news
- group: auth
  href: https://artifacts.apis.io/saphyre/security/saphyre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saphyre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saphyre.com/
coverage:
  checked: '2026-12-21'
  detail: OpenAPI endpoint returned HTML instead of a machine‑readable spec
  evidence:
  - status: 200
    url: https://app.saphyre.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Saphyre provides AI‑powered infrastructure for finance operations, offering solutions that automate and streamline complex workflows across capital markets, investment management, banking, and custody. Their platform enables asset servicers, brokers, and investment managers to manage trading accounts, legal agreements, securities funding, and trade exception resolution with intelligent automation, improving efficiency and reducing operational risk.
image: https://www.saphyre.com/wp-content/uploads/2024/04/theme-vdo.webp
layout: provider
modified: '2026-12-21'
name: Saphyre
nav: Providers
network: true
overview: Saphyre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Infrastructure, Automation, and Capital Markets.
random_paper: 4
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Saphyre Domain Security
  slug: saphyre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saphyre
tags:
- Finance
- Artificial Intelligence
- Infrastructure
- Automation
- Capital Markets
- Company
website: https://www.saphyre.com/
---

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
- group: other
  href: https://artifacts.apis.io/commercesync/hosts/commercesync-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commercesync-hosts.yml
- group: other
  href: https://artifacts.apis.io/commercesync/vendors/commercesync-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commercesync-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commercesync.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.commercesync.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commercesync.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/commercesync/security/commercesync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commercesync-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commercesync.com/
coverage:
  checked: '2026-11-16'
  detail: The provider's website offers HTML documentation but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.commercesync.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Commerce Sync provides an automated bookkeeping connector that syncs sales data from point‑of‑sale systems into QuickBooks Online, QuickBooks Desktop, and Xero. It supports multiple business types, offers historical data syncing for back‑dated sales, and includes features like daily sales summaries, category‑based accounting, and customer‑email invoicing. The service aims to reduce manual data entry, improve accounting accuracy, and streamline financial workflows for retailers, restaurants, salons, and other small businesses.
image: http://static1.squarespace.com/static/5f6a553c75d4bc05f122171e/t/64c28ce363389e2c80ba9c8f/1690471651731/CommerceSYNC-Logo-2023.png?format=1500w
layout: provider
modified: '2026-11-16'
name: Commerce Sync
nav: Providers
network: true
overview: 'Commerce Sync is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Automation, Bookkeeping, Integration, and Small Business.


  Commerce Sync''s developer surface includes support and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Commerce Sync Domain Security
  slug: commercesync-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commercesync
tags:
- Accounting
- Automation
- Bookkeeping
- Integration
- Small Business
website: https://commercesync.com/
---

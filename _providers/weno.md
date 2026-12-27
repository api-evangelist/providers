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
- description: Weno Exchange provides ePrescribing APIs for pharmacies, providers, and health‑tech platforms.
  name: Weno Exchange API
  slug: weno-exchange-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/weno/hosts/weno-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weno-hosts.yml
- group: other
  href: https://artifacts.apis.io/weno/vendors/weno-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weno-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.wenoexchange.com/login_page.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wenoexchange.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://wenoexchange.com/press/
- group: start
  title: ''
  type: Login
  url: https://wenoexchange.com/sign-in/
- group: start
  title: ''
  type: GettingStarted
  url: https://wenoexchange.com/get-started/
- group: auth
  href: https://artifacts.apis.io/weno/security/weno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wenoexchange.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://live.wenoexchange.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cert.wenoexchange.com/
- group: other
  href: https://artifacts.apis.io/weno/privacy/weno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weno-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: Documentation site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://cert.wenoexchange.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: WENO Exchange is an ePrescribing intermediary offering a stand‑alone eRx solution called WENO Online with FREE EPCS. It provides three easy, affordable APIs that enable pharmacies, providers, and health‑tech platforms to integrate ePrescribing, medication management, and electronic prescribing of controlled substances, supporting modern healthcare workflows and compliance requirements.
image: https://wenoexchange.com/wp-content/uploads/2025/06/Prices_for_WENO_Online_EPA_20250619.jpg
layout: provider
modified: '2026-10-26'
name: Weno Exchange
nav: Providers
network: true
overview: 'Weno Exchange is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, e-Prescribing, Healthcare, and Pharmacy.


  Weno Exchange''s developer surface includes support, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 16.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/weno/weno-2026-11-03T150123.png
security:
- kind: domain-security
  name: Weno Exchange Domain Security
  slug: weno-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: weno
tags:
- Company
- e-Prescribing
- Healthcare
- Pharmacy
website: https://wenoexchange.com/
---

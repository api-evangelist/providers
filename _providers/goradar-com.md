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
  href: https://artifacts.apis.io/goradar-com/hosts/goradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goradar-com/vendors/goradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goradar-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goradar-com/security/goradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goradar.com
- group: docs
  title: ''
  type: Documentation
  url: https://goradar.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goradar.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goradar.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/goradar-com/terms/goradar-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goradar-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goradar-com/privacy/goradar-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goradar-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goradar-com/eligibility/goradar-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goradar-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goradar-com/ai-preferences/goradar-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goradar-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goradar-com/data-license/goradar-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goradar-com-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: The provider's documentation site renders via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://goradar.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-24'
description: Radar provides autonomous retail solutions using advanced RFID technology to deliver real-time inventory visibility and checkout automation. Their platform tracks every item in a store with unprecedented speed and location accuracy, enabling instant restocking, precise customer behavior insights, and checkout‑free experiences. By combining high‑precision RFID with AI, Radar aims to transform retail operations, reduce costs, and improve shopper satisfaction across the entire supply chain.
image: https://goradar.com/wp-content/uploads/2017/11/RADAR_LOGO_ORANGE_MASTER_4X.png
layout: provider
modified: '2026-10-24'
name: Radar
nav: Providers
network: true
overview: 'Radar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, RFID, Inventory, and Automation.


  Radar''s developer surface includes documentation and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/goradar-com/goradar-com-2026-11-03T132940.png
security:
- kind: domain-security
  name: Radar Domain Security
  slug: goradar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goradar-com
tags:
- Company
- Retail
- RFID
- Inventory
- Automation
website: https://goradar.com
---

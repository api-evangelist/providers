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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cscsw/security/cscsw-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cscsw-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/cscsw/hosts/cscsw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cscsw-hosts.yml
- group: other
  href: https://artifacts.apis.io/cscsw/vendors/cscsw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cscsw-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cscsw.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cscsw.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cscsw.com/news/our-path-forward/
- group: other
  title: ''
  type: Leadership
  url: https://www.cscsw.com/about-us/leadership/
- group: auth
  href: https://artifacts.apis.io/cscsw/security/cscsw-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cscsw-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cscsw/security/cscsw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cscsw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cscsw.com
coverage:
  checked: '2026-12-13'
  detail: CSC ServiceWorks offers laundry and air vending services but provides no public API.
  evidence:
  - status: 200
    url: https://cscsw.com
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: CSC ServiceWorks provides technology-enabled laundry and air vending services for multi‑housing communities, convenience stores, hotels and other property owners across the United States and Canada. Leveraging a digital platform, they offer resident‑focused amenities, mobile payments, data insights and service automation to improve convenience and operational efficiency.
image: https://www.cscsw.com/wp-content/uploads/2019/10/shutterstock_790052500.png
layout: provider
modified: '2026-12-13'
name: CSC ServiceWorks
nav: Providers
network: true
overview: CSC ServiceWorks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laundry, Air Vending, Property Management, and Digital Platform.
random_paper: 27
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 9.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.75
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CSC ServiceWorks Domain Security
  slug: cscsw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CSC ServiceWorks Vulnerability Disclosure
  slug: cscsw-vulnerability-disclosure
  summary_line: no policy recorded
slug: cscsw
tags:
- Company
- Laundry
- Air Vending
- Property Management
- Digital Platform
website: https://cscsw.com
---

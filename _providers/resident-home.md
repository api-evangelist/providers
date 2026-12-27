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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/resident-home/well-known/resident-home-residenthome-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/resident-home-residenthome-security.txt
- group: auth
  href: https://artifacts.apis.io/resident-home/security/resident-home-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/resident-home-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/resident-home/well-known/resident-home-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/resident-home-www-security.txt
- group: auth
  href: https://artifacts.apis.io/resident-home/well-known/resident-home-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/resident-home-security.txt
- group: agent
  href: https://artifacts.apis.io/resident-home/well-known/resident-home-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resident-home-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.residenthome.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.residenthome.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.residenthome.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.residenthome.com/team/
- group: auth
  href: https://artifacts.apis.io/resident-home/security/resident-home-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/resident-home-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/resident-home/hosts/resident-home-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/resident-home-hosts.yml
- group: other
  href: https://artifacts.apis.io/resident-home/vendors/resident-home-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/resident-home-vendors.yml
- group: auth
  href: https://artifacts.apis.io/resident-home/security/resident-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resident-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://residenthome.com
coverage:
  checked: '2026-12-21'
  detail: Resident Home is a retail mattress seller with no public developer API.
  evidence:
  - status: 200
    url: https://www.residenthome.com
  reason: tenant-only
  state: none
created: '2026-12-20'
description: Resident Home is a retail mattress and sleep solutions provider based in the United States. It offers a range of mattresses, bedding accessories, and sleep‑related products through its online storefront and physical retail locations. The company focuses on delivering comfortable, high‑quality sleep experiences, leveraging modern materials and technology to improve customer satisfaction. While Resident Home operates a consumer‑facing e‑commerce platform, it does not expose a public developer API for third‑party integration.
image: https://www.residenthome.com/wp-content/uploads/2021/12/Careers-mobile.jpg
layout: provider
modified: '2026-12-20'
name: Resident Home
nav: Providers
network: true
overview: Resident Home is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mattress, Sleep, E-Commerce, and Retail.
random_paper: 12
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 10.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resident Home Domain Security
  slug: resident-home-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Resident Home Vulnerability Disclosure
  slug: resident-home-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: resident-home
tags:
- Company
- Mattress
- Sleep
- E-Commerce
- Retail
- Consumer
website: https://residenthome.com
---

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
  href: https://artifacts.apis.io/salted/hosts/salted-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salted-hosts.yml
- group: other
  href: https://artifacts.apis.io/salted/vendors/salted-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salted-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hellosalted.com/
- group: auth
  href: https://artifacts.apis.io/salted/security/salted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salted-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellosalted.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellosalted.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellosalted.com/terms-and-conditions
coverage:
  checked: '2026-12-24'
  detail: The provider's website does not offer any developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://www.hellosalted.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Salted is a digital-first restaurant brand platform building national, craveable food concepts for a new generation. The company focuses on creating clean, modern dining experiences, emphasizing innovation, sustainability, and customer engagement. Through its portfolio of brands, Salted aims to reshape how people eat by leveraging technology, data-driven insights, and a commitment to quality and community.
image: http://static1.squarespace.com/static/5ac299c9b40b9d27660ebc33/t/608cefdcd2f5c968e05c07db/1619849180758/new+plain+logo.png?format=1500w
layout: provider
modified: '2026-12-20'
name: Salted
nav: Providers
network: true
overview: 'Salted is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Food Tech, Digital Platform, and Brands.


  Salted''s developer surface includes documentation and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.42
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salted Domain Security
  slug: salted-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: salted
tags:
- Company
- Restaurant
- Food Tech
- Digital Platform
- Brands
website: https://www.hellosalted.com/
---

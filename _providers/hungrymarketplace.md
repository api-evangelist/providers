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
  href: https://artifacts.apis.io/hungrymarketplace/hosts/hungrymarketplace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hungrymarketplace-hosts.yml
- group: other
  href: https://artifacts.apis.io/hungrymarketplace/vendors/hungrymarketplace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hungrymarketplace-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryhungry.com/terms-and-privacy
- group: company
  title: ''
  type: Newsroom
  url: https://tryhungry.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tryhungry
- group: auth
  href: https://artifacts.apis.io/hungrymarketplace/security/hungrymarketplace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hungrymarketplace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryhungry.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://tryhungry.com/mcp
  - status: 403
    url: https://specials.tryhungry.com/mcp
  - status: 200
    url: https://tryhungry.com
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hungrymarketplace, operating under the brand HUNGRY, provides a workplace food‑catering platform that enables companies to order meals, snacks, and pantry items for their employees. The service offers group ordering, customizable menus, and a commitment to sustainability, including compostable packaging and tree‑planting initiatives. It aims to simplify catering logistics while fostering community and supporting local chefs.
image: https://hungry-production.s3.amazonaws.com/website/metadata_image.png
layout: provider
modified: '2026-12-03'
name: Hungrymarketplace
nav: Providers
network: true
overview: Hungrymarketplace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Catering, Workplace, and Sustainability.
random_paper: 30
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hungrymarketplace/hungrymarketplace-2026-12-08T215446.png
security:
- kind: domain-security
  name: Hungrymarketplace Domain Security
  slug: hungrymarketplace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hungrymarketplace
tags:
- Company
- Food
- Catering
- Workplace
- Sustainability
website: https://tryhungry.com
---

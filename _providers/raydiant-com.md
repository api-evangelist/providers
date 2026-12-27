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
  href: https://artifacts.apis.io/raydiant-com/well-known/raydiant-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raydiant-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/raydiant-com/hosts/raydiant-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raydiant-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/raydiant-com/vendors/raydiant-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raydiant-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.displai.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.displai.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.displai.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.displai.ai/displai/tutorial/setup-a-screen/
- group: docs
  title: ''
  type: Documentation
  url: https://help.displai.ai/
- group: auth
  href: https://artifacts.apis.io/raydiant-com/security/raydiant-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raydiant-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raydiant.com/
- group: other
  href: https://artifacts.apis.io/raydiant-com/privacy/raydiant-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raydiant-com-privacy-policy.yml
coverage:
  checked: '2026-10-22'
  detail: The provider's documentation site renders via JavaScript, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://www.displai.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Displai, the brand formerly known as Raydiant, provides digital signage, employee engagement tools, visitor insight analytics, and self‑service kiosks for brick‑and‑mortar businesses, including restaurants, retail, hospitality, commercial, education, and public services. It sells these solutions to enterprise brands that operate multiple locations.
image: https://srcdisplai.wpenginepowered.com/wp-content/uploads/2025/04/homepage-hero.webp
layout: provider
modified: '2026-10-21'
name: Raydiant
nav: Providers
network: true
overview: 'Raydiant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Signage, Employee Engagement, Visitor Analytics, Kiosk, and Brick And Mortar.


  Raydiant''s developer surface includes engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raydiant-com/raydiant-com-2026-11-03T141947.png
security:
- kind: domain-security
  name: Raydiant Domain Security
  slug: raydiant-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raydiant-com
tags:
- Digital Signage
- Employee Engagement
- Visitor Analytics
- Kiosk
- Brick And Mortar
- In-Location Experience
website: https://www.raydiant.com/
---

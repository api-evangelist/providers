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
  href: https://artifacts.apis.io/lamborghini/security/lamborghini-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lamborghini-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/lamborghini/hosts/lamborghini-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lamborghini-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lamborghini.com/en-en/privacy-legal
- group: company
  title: ''
  type: Newsroom
  url: https://www.lamborghini.com/en-en/newsroom
- group: auth
  href: https://artifacts.apis.io/lamborghini/security/lamborghini-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lamborghini-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lamborghini/security/lamborghini-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lamborghini-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lamborghini.com
coverage:
  checked: '2026-12-05'
  detail: Lamborghini is an automotive manufacturer with no public developer API.
  evidence:
  - status: 200
    url: https://www.lamborghini.com
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Automobili Lamborghini S.p.A. is an Italian luxury sports car manufacturer, owned by Audi AG. The official website offers information on models, company history, motorsport, dealership network, financial services, and corporate news. It provides legal and privacy policies, career opportunities, and contact details, reflecting the brand’s heritage and global presence.
image: https://www.lamborghini.com/sites/it-en/files/DAM/lamborghini/logos/2024/03_26/home_og_2024.jpg
layout: provider
modified: '2026-12-05'
name: Lamborghini
nav: Providers
network: true
overview: Lamborghini is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Luxury, Cars, and Italy.
random_paper: 4
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 7.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.39
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lamborghini/lamborghini-2026-12-08T223855.png
security:
- kind: domain-security
  name: Lamborghini Domain Security
  slug: lamborghini-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lamborghini Vulnerability Disclosure
  slug: lamborghini-vulnerability-disclosure
  summary_line: no policy recorded
slug: lamborghini
tags:
- Company
- Automotive
- Luxury
- Cars
- Italy
website: https://www.lamborghini.com
---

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
  href: https://artifacts.apis.io/chargesini/llms/chargesini-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chargesini-llms.txt
- group: other
  href: https://artifacts.apis.io/chargesini/hosts/chargesini-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chargesini-hosts.yml
- group: other
  href: https://artifacts.apis.io/chargesini/vendors/chargesini-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chargesini-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.chargesini.com/news
- group: auth
  href: https://artifacts.apis.io/chargesini/security/chargesini-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargesini-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chargesini.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chargesini.com/about-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chargesini.com/for-business/
- group: operate
  title: ''
  type: Support
  url: https://www.chargesini.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.chargesini.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chargesini.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chargesini.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/chargesini/terms/chargesini-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chargesini-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chargesini/privacy/chargesini-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chargesini-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chargesini/eligibility/chargesini-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chargesini-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chargesini/data-license/chargesini-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chargesini-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The website provides only marketing pages and no developer documentation or machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.chargesini.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: ChargeSini is a Malaysian electric vehicle (EV) charging network operator that installs, operates, and bills public and private chargers across Malaysia. It offers a mobile app for locating, reserving, and paying for charging sessions, supports fast DC charging up to 120 kW, and provides solutions for condos, businesses, and malls. The company emphasizes sustainability, offers subscription plans, and partners with local businesses to expand EV infrastructure.
image: https://www.chargesini.com/assets/og-image.jpg?v=2
layout: provider
modified: '2026-10-27'
name: Chargesini
nav: Providers
network: true
overview: 'Chargesini is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Malaysia, Sustainability, and Mobile App.


  Chargesini''s developer surface includes documentation, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 17.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chargesini/chargesini-2026-11-03T123858.png
security:
- kind: domain-security
  name: Chargesini Domain Security
  slug: chargesini-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chargesini
tags:
- Company
- EV Charging
- Malaysia
- Sustainability
- Mobile App
website: https://www.chargesini.com/
---

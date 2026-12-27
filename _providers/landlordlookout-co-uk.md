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
api_count: 1
apis:
- description: Provides tax digital guidance and software comparison for UK landlords.
  name: Landlord Lookout API
  slug: landlord-lookout-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/landlordlookout-co-uk/security/landlordlookout-co-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/landlordlookout-co-uk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/landlordlookout-co-uk/llms/landlordlookout-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landlordlookout-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/landlordlookout-co-uk/well-known/landlordlookout-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/landlordlookout-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/landlordlookout-co-uk/well-known/landlordlookout-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/landlordlookout-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/landlordlookout-co-uk/hosts/landlordlookout-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/landlordlookout-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/landlordlookout-co-uk/vendors/landlordlookout-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/landlordlookout-co-uk-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://landlordlookout.co.uk/sign-up-for-mtd/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://landlordlookout.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/landlordlookout-co-uk/security/landlordlookout-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/landlordlookout-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/landlordlookout-co-uk/security/landlordlookout-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landlordlookout-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://landlordlookout.co.uk/
coverage:
  checked: '2026-11-14'
  detail: The site offers tax guidance tools but does not provide a software API.
  evidence:
  - status: 200
    url: https://landlordlookout.co.uk/
  reason: not-a-software-company
  state: none
created: '2026-11-14'
description: Landlord Lookout provides an independent guide and software comparison tool to help UK landlords determine if they need Making Tax Digital (MTD) for Income Tax, understand the requirements, and select compliant software. The service aggregates rules sourced from GOV.UK, offers detailed checklists, and lists recommended MTD‑compatible software solutions, aiming to simplify tax compliance for property owners across the United Kingdom.
image: https://landlordlookout.co.uk/og-default.png
layout: provider
modified: '2026-11-14'
name: Landlord Lookout
nav: Providers
network: true
overview: 'Landlord Lookout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Landlords, Property, Tax, and United Kingdom.


  Landlord Lookout''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/landlordlookout-co-uk/landlordlookout-co-uk-2026-12-08T223911.png
security:
- kind: domain-security
  name: Landlord Lookout Domain Security
  slug: landlordlookout-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Landlord Lookout Vulnerability Disclosure
  slug: landlordlookout-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: landlordlookout-co-uk
tags:
- Company
- Landlords
- Property
- Tax
- United Kingdom
- Real Estate
website: https://landlordlookout.co.uk/
---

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
  href: https://artifacts.apis.io/trustedvillas-co-uk/llms/trustedvillas-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustedvillas-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/trustedvillas-co-uk/hosts/trustedvillas-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustedvillas-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustedvillas-co-uk/vendors/trustedvillas-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustedvillas-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trustedvillas-co-uk/security/trustedvillas-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustedvillas-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustedvillas.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.trustedvillas.co.uk/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.trustedvillas.co.uk/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustedvillas.co.uk/info/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustedvillas.co.uk/info/termsandconditions
coverage:
  checked: '2026-11-27'
  detail: TrustedVillas provides a rental platform but does not publish a public developer API.
  evidence:
  - status: 200
    url: https://www.trustedvillas.co.uk/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: TrustedVillas is a luxury villa rental platform offering a curated collection of premium holiday homes across Europe. Founded in 2003, the company provides instant booking, secure payments, and personalized concierge services for travelers seeking high‑end accommodations. With over 63,000 properties, TrustedVillas focuses on delivering exceptional experiences, comprehensive destination guides, and dedicated customer support.
image: https://www.trustedvillas.co.uk/Trusted-Villas-Hero-og.jpg
layout: provider
modified: '2026-11-27'
name: TrustedVillas
nav: Providers
network: true
overview: 'TrustedVillas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Luxury, Vacation, Rentals, and Europe.


  TrustedVillas'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 9.7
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
security:
- kind: domain-security
  name: TrustedVillas Domain Security
  slug: trustedvillas-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trustedvillas-co-uk
tags:
- Company
- Luxury
- Vacation
- Rentals
- Europe
website: https://www.trustedvillas.co.uk/
---

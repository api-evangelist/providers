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
api_count: 1
apis:
- description: API reference for Ekincare platform, providing endpoints for health benefits, claims, and analytics.
  name: Ekincare API
  slug: ekincare-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ekincare/vendors/ekincare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ekincare-vendors.yml
- group: agent
  href: https://artifacts.apis.io/ekincare/llms/ekincare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ekincare-llms.txt
- group: other
  href: https://artifacts.apis.io/ekincare/hosts/ekincare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ekincare-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ekincare.com/about/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.ekincare.com/company/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ekincare.com/about/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ekincare.com/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.ekincare.com/company/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.ekincare.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.ekincare.com/
- group: auth
  href: https://artifacts.apis.io/ekincare/security/ekincare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ekincare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ekincare.com
coverage:
  checked: '2026-12-01'
  detail: API documentation at https://api-docs.ekincare.com/ returns a JavaScript error page, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://api-docs.ekincare.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Ekincare provides an enterprise workforce health infrastructure platform in India, offering modules such as benefits administration, corporate health checkups, care engagement, AI-driven health insights, data analytics, claim management, and flexible policy solutions. The platform serves corporates, brokers, insurers, and providers, aiming to improve employee health outcomes and streamline health benefit administration across organizations.
image: https://d2667ouk2zvn9v.cloudfront.net/assets/og-7433d7c2f939af7eea05e9419368da85cf42e6e83094e4ccf6f60626f2db2dcb.jpg
layout: provider
modified: '2026-11-30'
name: Ekincare
nav: Providers
network: true
overview: 'Ekincare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Workforce, Benefits, and India.


  Ekincare''s developer surface includes engineering blog, documentation, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ekincare Domain Security
  slug: ekincare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ekincare
tags:
- Company
- Health Tech
- Workforce
- Benefits
- India
website: https://www.ekincare.com
---

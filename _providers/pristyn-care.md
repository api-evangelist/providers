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
- description: API documentation is hosted at hospitals.pristyncare.com/docs but no machine‑readable contract (OpenAPI/GraphQL/etc.) was found.
  name: Pristyn Care API
  slug: pristyn-care-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pristyn-care/llms/pristyn-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pristyn-care-llms.txt
- group: other
  href: https://artifacts.apis.io/pristyn-care/hosts/pristyn-care-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pristyn-care-hosts.yml
- group: other
  href: https://artifacts.apis.io/pristyn-care/vendors/pristyn-care-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pristyn-care-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pristyncare.com/company/terms-and-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pristyncare.com/company/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.pristyncare.com/company/press/
- group: company
  title: ''
  type: Blog
  url: https://www.pristyncare.com/blog/
- group: auth
  href: https://artifacts.apis.io/pristyn-care/security/pristyn-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pristyn-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pristyncare.com
coverage:
  checked: '2026-12-17'
  detail: Docs page at https://hospitals.pristyncare.com/docs is a JavaScript‑rendered SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://hospitals.pristyncare.com/docs
  - status: 401
    url: https://api.pristyncare.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Pristyn Care is a leading healthcare provider in India offering minimally invasive surgical procedures across more than 50 conditions, including piles, fissures, hernias, kidney stones, and ENT ailments. Their platform enables patients to book appointments with specialist surgeons, access pre‑ and post‑operative care, and receive personalized treatment plans through a modern, user‑friendly website.
image: https://img.pristyncare.com/new_brand%2Felements%2Fanup_prakash_desktop.webp
layout: provider
modified: '2026-12-17'
name: Pristyn Care
nav: Providers
network: true
overview: 'Pristyn Care is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Surgery, India, and Medical.


  Pristyn Care''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 10.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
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
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pristyn Care Domain Security
  slug: pristyn-care-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pristyn-care
tags:
- Company
- Healthcare
- Surgery
- India
- Medical
website: https://www.pristyncare.com
---

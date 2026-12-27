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
  href: https://artifacts.apis.io/nxtwave/llms/nxtwave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nxtwave-llms.txt
- group: other
  href: https://artifacts.apis.io/nxtwave/hosts/nxtwave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nxtwave-hosts.yml
- group: other
  href: https://artifacts.apis.io/nxtwave/vendors/nxtwave-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nxtwave-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nxtwave.in/terms-and-conditions
- group: start
  href: https://forms.ccbp.in/register/niat-talk-to-career-expert?invite_code=TP3YSU
  title: ''
  type: SignUp
  url: https://forms.ccbp.in/register/niat-talk-to-career-expert?utm_campaign=ccbp-website&utm_source=home-page-card&utm_medium=website&invite_code=TP3YSU
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nxtwave.in/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.ccbp.in/
- group: company
  title: ''
  type: Blog
  url: https://www.nxtwave.in/blog
- group: auth
  href: https://artifacts.apis.io/nxtwave/security/nxtwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nxtwave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nxtwave.in
coverage:
  checked: '2026-12-17'
  detail: Provider's developer portal at https://portal.ccbp.in/ renders a JavaScript SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://portal.ccbp.in/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Nxtwave is an Indian ed‑tech company offering software‑development training and certification programs. It partners with CCBP to deliver 4.0 certification, runs intensive and academy courses, and has been recognized by Forbes India 30 Under 30, Times Business Awards and the World Economic Forum as a technology pioneer. Nxtwave aims to upskill students across India and abroad, placing graduates with leading tech firms.
image: https://cdn.prod.website-files.com/5fa61cbbf0d432b3230f62b1/62444031718f404cdfbea4cb_CCBP_Home_OG_1.png
layout: provider
modified: '2026-12-17'
name: Nxtwave
nav: Providers
network: true
overview: 'Nxtwave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Training, Software Development, Certification, and India.


  Nxtwave''s developer surface includes signup flow, engineering blog, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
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
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nxtwave Domain Security
  slug: nxtwave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nxtwave
tags:
- Education
- Training
- Software Development
- Certification
- India
website: https://www.nxtwave.in
---

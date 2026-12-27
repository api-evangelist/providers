---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hokali/plans/hokali-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hokali-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hokali/well-known/hokali-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hokali-well-known.yml
- group: other
  href: https://artifacts.apis.io/hokali/hosts/hokali-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hokali-hosts.yml
- group: other
  href: https://artifacts.apis.io/hokali/vendors/hokali-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hokali-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hokali/security/hokali-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hokali-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hokali.com/
- group: company
  title: ''
  type: About
  url: https://www.hokali.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.hokali.com/hokali-blog
- group: operate
  title: ''
  type: FAQ
  url: https://www.hokali.com/faqs
- group: start
  title: ''
  type: Login
  url: https://login.hokali.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hokali.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hokali.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://apply.workable.com/hokali/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hokali
created: '2026-12-16'
description: HOKALI (Hokali, Inc., a Delaware corporation based in San Francisco) is a Y Combinator-backed (2022) education company founded in 2020 by Tomás Bisi and Ignacio Javier Viau that partners with schools and districts to deliver onsite after-school, aftercare, recess, ELOP and summer camp enrichment programs led by vetted educators, and runs an all-in-one enrichment programs platform for finding, booking and managing whole-child programming, including parent registrations, multi-school management and educator follow-up.
image: https://framerusercontent.com/assets/I0Y4NtL0ScL88QIfpRnkICyR0.jpg
layout: provider
modified: '2026-12-16'
name: HOKALI
nav: Providers
network: true
overview: 'HOKALI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, After-School Programs, and Enrichment Programs.


  HOKALI''s developer surface includes engineering blog, FAQ, and 12 more developer resources.'
plans:
- name: HOKALI Plans Pricing
  plan_count: 2
  slug: hokali-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: HOKALI Rate Limits
  slug: hokali-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 18.4
      score: 17.1
      weight: 0.15
    base: 14.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.1
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HOKALI Domain Security
  slug: hokali-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hokali
tags:
- Company
- Education
- EdTech
- After-School Programs
- Enrichment Programs
- K-12
- Summer Camps
- Scheduling
website: https://www.hokali.com/
---

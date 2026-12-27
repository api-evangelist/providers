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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/petscreening/well-known/petscreening-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/petscreening-well-known.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.petscreening.com/trust-center
- group: operate
  title: ''
  type: Support
  url: https://www.petscreening.com/help-center
- group: start
  title: ''
  type: SignUp
  url: https://app.petscreening.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.petscreening.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.petscreening.com/blog-categories/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.petscreening.com/blog-types/press
- group: company
  title: ''
  type: Blog
  url: https://www.petscreening.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PetScreening
- group: other
  href: https://artifacts.apis.io/petscreening/hosts/petscreening-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/petscreening-hosts.yml
- group: other
  href: https://artifacts.apis.io/petscreening/vendors/petscreening-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/petscreening-vendors.yml
- group: auth
  href: https://artifacts.apis.io/petscreening/security/petscreening-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petscreening-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.petscreening.com
created: '2026-12-18'
description: PetScreening offers pet policy management software that helps residential and commercial property managers streamline assistance‑animal reviews and pet‑owner applications. The platform provides tools for verifying assistance animals per HUD and FHAct guidelines, managing pet populations, and integrating with property‑management systems such as Yardi, Entrata, and Buildium. It is used by long‑term rentals, HOAs, vacation rentals, and other pet‑friendly property operators.
image: https://cdn.prod.website-files.com/627bb6cb0c9f03203e49b1b9/62c6c69392ffcdf491c1e01b_ps-opengraph.png
layout: provider
modified: '2026-12-18'
name: Petscreening
nav: Providers
network: true
overview: 'Petscreening is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pet Policy Management, Property Management, Assistance Animals, HOA, and Vacation Rentals.


  Petscreening''s developer surface includes support, signup flow, pricing, engineering blog, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 13.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.4
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Petscreening Domain Security
  slug: petscreening-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: petscreening
tags:
- Pet Policy Management
- Property Management
- Assistance Animals
- HOA
- Vacation Rentals
- Integration
website: https://www.petscreening.com
---

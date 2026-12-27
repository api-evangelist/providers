---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/excellence-learning/plans/excellence-learning-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/excellence-learning-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/excellence-learning/well-known/excellence-learning-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/excellence-learning-well-known.yml
- group: other
  href: https://artifacts.apis.io/excellence-learning/hosts/excellence-learning-hosts.yml
  title: ''
  type: Hosts
  url: hosts/excellence-learning-hosts.yml
- group: other
  href: https://artifacts.apis.io/excellence-learning/vendors/excellence-learning-vendors.yml
  title: ''
  type: Vendors
  url: vendors/excellence-learning-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://excellence-ai.com/
- group: auth
  href: https://artifacts.apis.io/excellence-learning/security/excellence-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/excellence-learning-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://app.excellence-ai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://excellence-ai.com/tarifs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://excellence-ai.com/cgu/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://excellence-ai.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://excellence-ai.com/confidentialite/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/excellence-ai/
- group: other
  title: ''
  type: Email
  url: mailto:contact@excellence-ai.com
created: '2026-12-16'
description: Excellence Learning (SAS, Boulogne-Billancourt, France; YC W25) publishes Excellence, a French AI tutor for mathematics and physics-chemistry covering students from 6e (middle school) through prépa (preparatory classes). The tutor gives hints rather than answers so the student reasons on their own, following their teacher's requirements, and is offered to students, parents, teachers and schools via the web app at app.excellence-ai.com and iOS/Android mobile apps.
image: https://excellence-ai.com/assets/medias/excellence-partage.jpg
layout: provider
modified: '2026-12-16'
name: Excellence Learning
nav: Providers
network: true
overview: 'Excellence Learning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and Tutoring.


  Excellence Learning''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: Excellence Learning Plans Pricing
  plan_count: 4
  slug: excellence-learning-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.37
      facet: regulatory
      mean: 18.4
      score: 15.9
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Excellence Learning Domain Security
  slug: excellence-learning-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: excellence-learning
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- Tutoring
- Mathematics
- France
- Y Combinator
website: https://excellence-ai.com/
---

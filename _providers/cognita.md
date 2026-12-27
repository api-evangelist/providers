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
- group: other
  href: https://artifacts.apis.io/cognita/vendors/cognita-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cognita-vendors.yml
- group: other
  href: https://artifacts.apis.io/cognita/hosts/cognita-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cognita-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.cognita.com/our-careers/register-interest/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cognita.com/privacy-and-cookie-policy/
- group: auth
  href: https://artifacts.apis.io/cognita/security/cognita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognita-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cognita.com
coverage:
  checked: '2026-12-13'
  detail: The provider's website returns HTML but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://www.cognita.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cognita Schools is a global network of independent schools providing education from early years to secondary levels across multiple countries. Their mission is to help students and educators thrive in a rapidly evolving world, offering innovative curricula, personalized learning, and a supportive community. The organization focuses on holistic development, integrating technology, wellbeing, and cultural awareness to prepare learners for future challenges.
layout: provider
modified: '2026-12-13'
name: Cognita
nav: Providers
network: true
overview: 'Cognita is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Schools, International, K-12, and Community.


  Cognita''s developer surface includes signup flow and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.78
      facet: regulatory
      mean: 18.4
      score: 6.5
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cognita Domain Security
  slug: cognita-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cognita
tags:
- Education
- Schools
- International
- K-12
- Community
website: https://cognita.com
---

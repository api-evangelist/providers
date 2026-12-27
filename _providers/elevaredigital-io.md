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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/elevaredigital-io/well-known/elevaredigital-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elevaredigital-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/elevaredigital-io/hosts/elevaredigital-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevaredigital-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/elevaredigital-io/vendors/elevaredigital-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elevaredigital-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elevaredigital-io/security/elevaredigital-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevaredigital-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elevaredigital.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elevaredigital.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elevaredigital.io/terms
coverage:
  checked: '2026-11-06'
  detail: No public API documentation or machine-readable contract was found on the provider's website or API hosts.
  evidence:
  - status: 200
    url: https://elevaredigital.io/
  reason: no-developer-program
  state: none
created: '2026-11-06'
description: Elevare Digital is a New Jersey‑based technology company offering a portfolio of digital products across education, faith, finance, and career development. Their flagship apps include CodeCity for gamified coding education, an AI‑driven scripture companion, and a bill‑negotiation tool that helps users reduce debt and manage finances. Elevare Digital ships globally, emphasizing community, accessibility, and innovative learning experiences.
layout: provider
modified: '2026-11-06'
name: Elevare Digital
nav: Providers
network: true
overview: Elevare Digital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Faith, Finance, Career Tech, and New Jersey.
random_paper: 15
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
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
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elevare Digital Domain Security
  slug: elevaredigital-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elevaredigital-io
tags:
- Education
- Faith
- Finance
- Career Tech
- New Jersey
website: https://elevaredigital.io/
---

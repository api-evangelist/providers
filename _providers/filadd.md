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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/filadd/hosts/filadd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filadd-hosts.yml
- group: other
  href: https://artifacts.apis.io/filadd/vendors/filadd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filadd-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.filadd.com/
- group: auth
  href: https://artifacts.apis.io/filadd/security/filadd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filadd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filadd.com/
coverage:
  checked: '2026-12-16'
  detail: Front page returns a JavaScript shell with no machine-readable API spec.
  evidence:
  - status: 200
    url: https://filadd.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Filadd provides personalized preparation courses for university entrance exams across multiple countries in Latin America. Their platform offers tailored study plans, practice tests, and coaching for exams such as PAES, NEET, ICFES, and ENEM, serving over 30,000 students. Filadd aims to help learners achieve admission to their desired universities through adaptive learning technology and expert guidance.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/o9SH7f58IQdUVDyRoV59zZmhXbt2/social-images/social-1775064663181-portada_filadd.webp
layout: provider
modified: '2026-12-16'
name: Filadd
nav: Providers
network: true
overview: 'Filadd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, Test Prep, Latin America, and E-Learning.


  Filadd''s developer surface includes documentation and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.13
      facet: regulatory
      mean: 18.4
      score: 4.2
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.55
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Filadd Domain Security
  slug: filadd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: filadd
tags:
- Education
- EdTech
- Test Prep
- Latin America
- E-Learning
website: https://filadd.com/
---

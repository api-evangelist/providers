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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dalux/well-known/dalux-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dalux-well-known.yml
- group: other
  href: https://artifacts.apis.io/dalux/vendors/dalux-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dalux-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dalux.com/
- group: other
  href: https://artifacts.apis.io/dalux/hosts/dalux-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dalux-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dalux.com/terms-and-conditions-noncommercial-use/
- group: operate
  title: ''
  type: Support
  url: https://support.dalux.com/hc/
- group: start
  title: ''
  type: SignUp
  url: https://www.dalux.com/sign-up-field-basic/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dalux.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.dalux.com/blog/
- group: auth
  href: https://artifacts.apis.io/dalux/security/dalux-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dalux-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dalux/security/dalux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dalux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dalux.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.dalux.com
  reason: no-developer-program
  state: none
created: '2026-11-04'
description: Dalux, founded in 2005 in Copenhagen, Denmark, provides digital construction software including BIM viewers, field management, and asset management tools. It aims to make the construction industry more efficient and sustainable through digitalization, offering solutions for design, on‑site management, and facility operations, serving a global customer base across commercial, residential, healthcare, and infrastructure sectors.
image: https://www.dalux.com/wp-content/uploads/2026/06/building.png
layout: provider
modified: '2026-11-04'
name: Dalux
nav: Providers
network: true
overview: 'Dalux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, BIM, Software, Digitalization, and Denmark.


  Dalux''s developer surface includes support, signup flow, engineering blog, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dalux Domain Security
  slug: dalux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Dalux Trust Center
  slug: dalux-trust-center
  summary_line: ISO 27001, GDPR
slug: dalux
tags:
- Construction
- BIM
- Software
- Digitalization
- Denmark
website: https://www.dalux.com
---

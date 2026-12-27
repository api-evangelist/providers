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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/liveschool/hosts/liveschool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liveschool-hosts.yml
- group: other
  href: https://artifacts.apis.io/liveschool/vendors/liveschool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liveschool-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveschool.net/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liveschool.net/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://liveschool.net/get-started/
- group: company
  title: ''
  type: Blog
  url: http://blog.liveschool.net/
- group: auth
  href: https://artifacts.apis.io/liveschool/security/liveschool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveschool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liveschool.net
coverage:
  checked: '2026-12-06'
  detail: The provider's documentation pages are HTML only and contain no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://liveschool.net/get-started/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Liveschool is a music production school based in Sydney, Australia, offering Ableton Certified courses, workshops, and community events. It provides training for aspiring producers, DJs, and audio engineers, with both in‑person and online options. The school emphasizes hands‑on learning, industry‑standard tools, and mentorship from professional trainers, aiming to equip students with practical skills for a career in music production.
image: https://liveschool.net
layout: provider
modified: '2026-12-06'
name: Liveschool
nav: Providers
network: true
overview: 'Liveschool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Music Production, Ableton, Sydney, and E-Learning.


  Liveschool''s developer surface includes getting-started guide, engineering blog, and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveschool/liveschool-2026-12-08T225011.png
security:
- kind: domain-security
  name: Liveschool Domain Security
  slug: liveschool-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liveschool
tags:
- Education
- Music Production
- Ableton
- Sydney
- E-Learning
website: https://liveschool.net
---

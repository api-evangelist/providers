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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/torigen/vendors/torigen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/torigen-vendors.yml
- group: agent
  href: https://artifacts.apis.io/torigen/well-known/torigen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/torigen-well-known.yml
- group: other
  href: https://artifacts.apis.io/torigen/hosts/torigen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/torigen-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.torigen.com/
- group: auth
  href: https://artifacts.apis.io/torigen/security/torigen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torigen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.torigen.com/
- group: company
  title: ''
  type: Blog
  url: https://www.torigen.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.torigen.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.torigen.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://www.torigen.vet/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/torigen-pharmaceuticals
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/torigenpharmaceuticals/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/torigenpets/
created: '2026-12-23'
description: Torigen, Inc. (Torigen Pharmaceuticals) is a veterinary animal-health company offering comprehensive cancer diagnostics and individualized immunotherapy for pets. Founded by Dr. Mark Suckow and Ashley Kalinauskas with technology from the University of Notre Dame, it runs Torigen Specialty Pathology (TSP) for oncology diagnostics and sells VimClara, an autologous cancer vaccine kit that produces a personalized vaccine from a patient's own tumor tissue, plus free Tumor Collection Kits and a clinic portal for veterinarians. No public developer API, documentation or API reference is published on its site.
image: https://assets.softr-files.com/applications/aab52405-75db-432c-86b0-281dbf949066/assets/5606d441-3066-4660-a4b7-af98ac884a60.jpeg
layout: provider
modified: '2026-12-25'
name: Torigen
nav: Providers
network: true
overview: 'Torigen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Animal Health, Veterinary, Oncology, and Immunotherapy.


  Torigen''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 10.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Torigen Domain Security
  slug: torigen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: torigen
tags:
- Company
- Animal Health
- Veterinary
- Oncology
- Immunotherapy
- Diagnostics
- Pathology
- Biotechnology
website: https://www.torigen.com/
---

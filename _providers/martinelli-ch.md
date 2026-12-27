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
  href: https://artifacts.apis.io/martinelli-ch/hosts/martinelli-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/martinelli-ch-hosts.yml
- group: auth
  href: https://artifacts.apis.io/martinelli-ch/security/martinelli-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/martinelli-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://martinelli.ch/
- group: company
  title: ''
  type: Blog
  url: https://martinelli.ch/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/martinellich/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://martinelli.ch/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://martinelli.ch/feedlet/support/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://martinelli.ch/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: Martinelli is a Swiss consulting and software development firm specializing in modernizing enterprise Java applications using spec‑driven development, AI‑augmented processes, and technologies like jOOQ and Vaadin. The company offers consulting, training, and custom software solutions, emphasizing incremental modernization without disruptive rewrites.
image: https://martinelli.ch/wp-content/uploads/2025/05/SwissDigitalServices_Logo.png
layout: provider
modified: '2026-11-18'
name: Martinelli
nav: Providers
network: true
overview: 'Martinelli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Software Development, Java, Artificial Intelligence, and Modernization.


  Martinelli''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/martinelli-ch/martinelli-ch-2026-12-08T230243.png
security:
- kind: domain-security
  name: Martinelli Domain Security
  slug: martinelli-ch-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: martinelli-ch
tags:
- Consulting
- Software Development
- Java
- Artificial Intelligence
- Modernization
website: https://martinelli.ch/
---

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
- group: auth
  href: https://artifacts.apis.io/serdaroztetik-com/security/serdaroztetik-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/serdaroztetik-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/serdaroztetik-com/well-known/serdaroztetik-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/serdaroztetik-com-security.txt
- group: agent
  href: https://artifacts.apis.io/serdaroztetik-com/well-known/serdaroztetik-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serdaroztetik-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/serdaroztetik-com/hosts/serdaroztetik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serdaroztetik-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/radres
- group: auth
  href: https://artifacts.apis.io/serdaroztetik-com/security/serdaroztetik-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/serdaroztetik-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/serdaroztetik-com/security/serdaroztetik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serdaroztetik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serdaroztetik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://serdaroztetik.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://serdaroztetik.com/
- group: operate
  title: ''
  type: Support
  url: https://serdaroztetik.com/about/
coverage:
  checked: '2026-11-24'
  detail: No API documentation or machine-readable contracts were found on the provider's domain.
  evidence:
  - status: 0
    url: https://api.serdaroztetik.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-24'
description: Oztetik Solutions, founded by Serdar Oztetik, offers a suite of AI‑enhanced productivity tools including Keep Awake for macOS, Diskscape for visualizing disk usage, PhoneMic and PhoneCam for turning smartphones into microphones and webcams, and various mobile apps like Guess the Person and Rune Clock. Based in Bærum, Norway, the company provides cross‑platform solutions for developers and end‑users, integrating with iOS, Android, Windows, and Linux environments.
layout: provider
modified: '2026-11-24'
name: Oztetik Solutions
nav: Providers
network: true
overview: 'Oztetik Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, macOS, Android, and Norway.


  Oztetik Solutions'' developer surface includes documentation, pricing, support, and 8 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.34
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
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
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oztetik Solutions Domain Security
  slug: serdaroztetik-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Oztetik Solutions Vulnerability Disclosure
  slug: serdaroztetik-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: serdaroztetik-com
tags:
- Artificial Intelligence
- Productivity
- macOS
- Android
- Norway
website: https://serdaroztetik.com/
---

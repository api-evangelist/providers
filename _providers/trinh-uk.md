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
  href: https://artifacts.apis.io/trinh-uk/security/trinh-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trinh-uk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/trinh-uk/llms/trinh-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trinh-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/trinh-uk/well-known/trinh-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trinh-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/trinh-uk/well-known/trinh-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trinh-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/trinh-uk/hosts/trinh-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trinh-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/trinh-uk/vendors/trinh-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trinh-uk-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trinh.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ptrinh.gpg
- group: auth
  href: https://artifacts.apis.io/trinh-uk/security/trinh-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trinh-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trinh-uk/security/trinh-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trinh-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trinh.uk/
coverage:
  checked: '2026-11-27'
  detail: The provider's site is a personal portfolio with no API offering.
  evidence:
  - status: 200
    url: https://trinh.uk/
  reason: not-a-software-company
  state: none
created: '2026-11-26'
description: Phil Trinh is a Singapore‑based founder and builder who runs multiple SaaS platforms and services, including SenPrints, Printik, and AloRide. He previously engineered software at SIG and Grab, holds several software patents, and contributes to blockchain initiatives in Vietnam. The trinh.uk site showcases his portfolio, contact information, and links to his projects and open‑source repositories.
image: https://trinh.uk/api/og
layout: provider
modified: '2026-11-26'
name: Phil Trinh
nav: Providers
network: true
overview: Phil Trinh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Founder, Software-as-a-Service, Singapore, Blockchain, and Open Source.
random_paper: 18
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phil Trinh Domain Security
  slug: trinh-uk-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: Phil Trinh Vulnerability Disclosure
  slug: trinh-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trinh-uk
tags:
- Founder
- Software-as-a-Service
- Singapore
- Blockchain
- Open Source
website: https://trinh.uk/
---

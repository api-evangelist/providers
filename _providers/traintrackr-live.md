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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/traintrackr-live/security/traintrackr-live-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/traintrackr-live-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/traintrackr-live/conformance/traintrackr-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traintrackr-live-conformance.yml
- group: auth
  href: https://artifacts.apis.io/traintrackr-live/well-known/traintrackr-live-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/traintrackr-live-security.txt
- group: agent
  href: https://artifacts.apis.io/traintrackr-live/well-known/traintrackr-live-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traintrackr-live-well-known.yml
- group: other
  href: https://artifacts.apis.io/traintrackr-live/hosts/traintrackr-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/traintrackr-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/traintrackr-live/vendors/traintrackr-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/traintrackr-live-vendors.yml
- group: auth
  href: https://artifacts.apis.io/traintrackr-live/security/traintrackr-live-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/traintrackr-live-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traintrackr-live/security/traintrackr-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traintrackr-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traintrackr.live/
- group: docs
  title: ''
  type: Documentation
  url: https://traintrackr.live/docs
- group: start
  title: ''
  type: Login
  url: https://traintrackr.live/signin/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traintrackr.live/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traintrackr.live/terms
coverage:
  checked: '2026-11-27'
  detail: Docs page at https://traintrackr.live/docs is a JavaScript-rendered site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://traintrackr.live/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Traintrackr provides AI-powered live UK train times via integration with Claude and ChatGPT. Users can sign in with email, no password, and view real-time departure boards for stations like London Liverpool Street. The service aggregates data from National Rail Enquiries and offers a connector for AI chatbots to fetch live schedules, enhancing conversational experiences with accurate transport information.
image: https://traintrackr.live/static/img/share.1b699253fd33.png
layout: provider
modified: '2026-11-26'
name: Traintrackr
nav: Providers
network: true
overview: 'Traintrackr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Transportation, Live Data, United Kingdom, and Train Times.


  Traintrackr''s developer surface includes documentation and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Traintrackr Domain Security
  slug: traintrackr-live-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Traintrackr Vulnerability Disclosure
  slug: traintrackr-live-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: traintrackr-live
tags:
- Artificial Intelligence
- Transportation
- Live Data
- United Kingdom
- Train Times
website: https://traintrackr.live/
---

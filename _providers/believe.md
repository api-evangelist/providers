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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Believe services as described on the Believe for Artists page.
  name: Believe API
  slug: believe-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.believe.com/feed/
- group: design
  href: https://artifacts.apis.io/believe/conformance/believe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/believe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/believe/llms/believe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/believe-llms.txt
- group: agent
  href: https://artifacts.apis.io/believe/well-known/believe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/believe-well-known.yml
- group: other
  href: https://artifacts.apis.io/believe/hosts/believe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/believe-hosts.yml
- group: other
  href: https://artifacts.apis.io/believe/vendors/believe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/believe-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.believe.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/believe/security/believe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/believe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.believe.com/
- group: commercial
  title: ''
  type: Legal
  url: https://www.believe.com/legal/
- group: company
  title: ''
  type: Careers
  url: https://careers.believe.com
coverage:
  checked: '2026-09-27'
  detail: Docs are rendered via JavaScript and no OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://www.believe.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Believe is a global artist development company that provides recording, publishing, and distribution services. It works with independent artists, songwriters, record labels, and music publishers to develop careers, protect rights, and collect royalties worldwide. The company operates in more than 50 countries and supports its partners with technology, expertise, and operational support.
layout: provider
modified: '2026-10-06'
name: Believe
nav: Providers
network: true
overview: 'Believe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Artist Development, Songwriters, Record Labels, and Publishers.


  Believe''s developer surface includes legal docs and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 8.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 8.2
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/believe/believe-2026-10-11T101826.png
security:
- kind: domain-security
  name: Believe Domain Security
  slug: believe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: believe
tags:
- Music
- Artist Development
- Songwriters
- Record Labels
- Publishers
- Distribution
website: https://www.believe.com/
---

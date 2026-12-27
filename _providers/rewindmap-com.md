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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rewindmap-com/llms/rewindmap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rewindmap-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rewindmap-com/well-known/rewindmap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rewindmap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rewindmap-com/hosts/rewindmap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rewindmap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rewindmap-com/vendors/rewindmap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rewindmap-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Seshat-Global-History-Databank/cliopatria/releases/tag/v0.2.1
- group: auth
  href: https://artifacts.apis.io/rewindmap-com/security/rewindmap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rewindmap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rewindmap.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rewindmap.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rewindmap.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://rewindmap.com/contact/
coverage:
  checked: '2026-11-23'
  detail: RewindMap provides a historical map interface but does not expose a public API.
  evidence:
  - status: 200
    url: https://rewindmap.com/
  reason: not-a-software-company
  state: none
created: '2026-11-23'
description: RewindMap is an independent open‑access historical cartography project that provides an interactive world‑map interface allowing users to explore geopolitical boundaries and cultural regions across millennia. It aggregates data from scholarly sources, public datasets, and community contributions to create a visual timeline of world history for educators, researchers, and enthusiasts.
image: https://rewindmap.com/og.png
layout: provider
modified: '2026-11-23'
name: RewindMap
nav: Providers
network: true
overview: 'RewindMap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include History, Education, Open Data, Cartography, and Interactive.


  RewindMap''s developer surface includes changelog and 9 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.71
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RewindMap Domain Security
  slug: rewindmap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: rewindmap-com
tags:
- History
- Education
- Open Data
- Cartography
- Interactive
website: https://rewindmap.com/
---

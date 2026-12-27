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
  href: https://artifacts.apis.io/historicalsoundscapes-com/hosts/historicalsoundscapes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/historicalsoundscapes-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.historicalsoundscapes.com/accounts/login/
- group: auth
  href: https://artifacts.apis.io/historicalsoundscapes-com/security/historicalsoundscapes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/historicalsoundscapes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://historicalsoundscapes.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://historicalsoundscapes.com/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: Historical Soundscapes curates and presents a collection of historic sound recordings and soundscapes from the 12th to 18th centuries. The website offers a searchable archive of audio files, contextual information, and educational resources that explore the acoustic heritage of past eras. It serves researchers, educators, and enthusiasts interested in auditory history and cultural preservation.
layout: provider
modified: '2026-11-11'
name: Historical Soundscapes
nav: Providers
network: true
overview: Historical Soundscapes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 30
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/historicalsoundscapes-com/historicalsoundscapes-com-2026-12-08T214759.png
security:
- kind: domain-security
  name: Historical Soundscapes Domain Security
  slug: historicalsoundscapes-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: historicalsoundscapes-com
tags:
- Company
website: https://historicalsoundscapes.com/
---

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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/iluvatar-corex/hosts/iluvatar-corex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iluvatar-corex-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.iluvatar.com/
- group: auth
  href: https://artifacts.apis.io/iluvatar-corex/security/iluvatar-corex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iluvatar-corex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iluvatar-corex/security/iluvatar-corex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iluvatar-corex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iluvatar.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://iluvatar.com
  - status: 200
    url: https://www.hiive.com/securities/iluvatar-corex-stock
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: 'Iluvatar Corex is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-03'
name: Iluvatar Corex
nav: Providers
network: true
overview: 'Iluvatar Corex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Iluvatar Corex''s developer surface includes documentation and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 4.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 26.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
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
screenshot: https://apis.io/screenshots/iluvatar-corex/iluvatar-corex-2026-12-08T220139.png
security:
- kind: domain-security
  name: Iluvatar Corex Domain Security
  slug: iluvatar-corex-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Iluvatar Corex Vulnerability Disclosure
  slug: iluvatar-corex-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: iluvatar-corex
tags:
- Company
website: https://iluvatar.com
---

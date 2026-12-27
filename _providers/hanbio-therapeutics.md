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
- group: agent
  href: https://artifacts.apis.io/hanbio-therapeutics/llms/hanbio-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hanbio-therapeutics-llms.txt
- group: agent
  href: https://artifacts.apis.io/hanbio-therapeutics/well-known/hanbio-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hanbio-therapeutics-well-known.yml
- group: other
  href: https://artifacts.apis.io/hanbio-therapeutics/hosts/hanbio-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hanbio-therapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hanbio-therapeutics/security/hanbio-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hanbio-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hanbioglobal.com/
coverage:
  checked: '2026-12-03'
  detail: HanBio's website provides only informational content and no developer program or public API.
  evidence:
  - status: 200
    url: https://hanbioglobal.com/
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: HanBio Therapeutics develops and manufactures cell platforms, including dermal papilla cells for hair regeneration, adipose-derived mesenchymal stem cells for regenerative applications, and peripheral blood-derived NK cells for immune-focused cell care. It provides cell isolation, large‑scale culture, cryopreservation, GMP manufacturing, and commercialization services to global healthcare partners.
layout: provider
modified: '2026-12-03'
name: HanBio Therapeutics
nav: Providers
network: true
overview: HanBio Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hair Regeneration, Stem Cell Platform, NK Cell Platform, GMP Manufacturing, and Biotechnology Partnerships.
random_paper: 7
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hanbio-therapeutics/hanbio-therapeutics-2026-12-08T213818.png
security:
- kind: domain-security
  name: HanBio Therapeutics Domain Security
  slug: hanbio-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hanbio-therapeutics
tags:
- Hair Regeneration
- Stem Cell Platform
- NK Cell Platform
- GMP Manufacturing
- Biotechnology Partnerships
website: https://hanbioglobal.com/
---

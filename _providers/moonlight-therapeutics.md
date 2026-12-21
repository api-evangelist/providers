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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/moonlight-therapeutics/hosts/moonlight-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moonlight-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/moonlight-therapeutics/vendors/moonlight-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moonlight-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moonlight-therapeutics/security/moonlight-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonlight-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moonlighttx.com
coverage:
  checked: '2026-12-19'
  detail: The provider's website is a Squarespace marketing site with no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://moonlighttherapeutics.com
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Moonlight Therapeutics is a biopharmaceutical company focused on developing innovative therapies that target the underlying mechanisms of disease. The company leverages cutting‑edge research in molecular biology and drug discovery to create treatments aimed at improving patient outcomes across a range of therapeutic areas. While detailed public information is limited, Moonlight Therapeutics positions itself as a forward‑looking organization committed to advancing science and delivering novel medical solutions.
layout: provider
modified: '2026-12-16'
name: Moonlight Therapeutics
nav: Providers
network: true
overview: Moonlight Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Therapeutics, Drug Discovery, and Innovation.
random_paper: 39
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.83
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moonlight Therapeutics Domain Security
  slug: moonlight-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moonlight-therapeutics
tags:
- Company
- Biopharma
- Therapeutics
- Drug Discovery
- Innovation
website: https://www.moonlighttx.com
---

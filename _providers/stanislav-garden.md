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
- group: agent
  href: https://artifacts.apis.io/stanislav-garden/llms/stanislav-garden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stanislav-garden-llms.txt
- group: other
  href: https://artifacts.apis.io/stanislav-garden/hosts/stanislav-garden-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stanislav-garden-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/khromov
- group: auth
  href: https://artifacts.apis.io/stanislav-garden/security/stanislav-garden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stanislav-garden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stanislav.garden/
coverage:
  checked: '2026-11-25'
  detail: The developer portal pages render via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://stanislav.garden/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Stanislav's Digital Garden is a personal developer hub run by Stanislav Khromov, a software engineer based in Stockholm, Sweden. The site showcases open‑source projects, Svelte and Astro experiments, AI tools, and personal blogs. It serves as a portfolio and a collection of interactive demos, providing documentation, source links, and contact information for the creator.
image: https://stanislav.garden/og.png
layout: provider
modified: '2026-11-25'
name: Stanislav's Digital Garden
nav: Providers
network: true
overview: Stanislav's Digital Garden is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Personal, Developers, Portfolio, Open Source, and Svelte.
random_paper: 11
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.06
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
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
  previous_composite: 4.1
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Stanislav's Digital Garden Domain Security
  slug: stanislav-garden-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: stanislav-garden
tags:
- Personal
- Developers
- Portfolio
- Open Source
- Svelte
website: https://stanislav.garden/
---

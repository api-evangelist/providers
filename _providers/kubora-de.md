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
  href: https://artifacts.apis.io/kubora-de/llms/kubora-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kubora-de-llms.txt
- group: other
  href: https://artifacts.apis.io/kubora-de/hosts/kubora-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kubora-de-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.kubora.de/hc/de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kubora.de/datenschutz/
- group: company
  title: ''
  type: Blog
  url: https://kubora.de/blog/
- group: auth
  href: https://artifacts.apis.io/kubora-de/security/kubora-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubora-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kubora.de/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.kubora.de/openapi.json
  - status: 404
    url: https://api.kubora.de/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Kubora provides a self‑storage comparison platform in Germany, allowing users to browse, compare and rent storage spaces from numerous providers. The service offers tools such as a price calculator, location finder, and various storage options including containers, garages, and private rooms. It targets both individual renters and operators, aiming to simplify the process of finding suitable storage solutions across over 1,500 locations.
image: https://img.kubora.de/_/rs:fit:1200:630:1:0/dpr:1/aHR0cHM6Ly91c2Vyc3RhdGljLmNvbS9mL2RjZjEzYjk2LTEwMmQtNGFmOC05YzA3LWQ0MDE5YzZhZjFhNS5wbmc.jpg
layout: provider
modified: '2026-11-14'
name: Kubora
nav: Providers
network: true
overview: 'Kubora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Self Storage, Comparison, Germany, Real Estate, and Logistics.


  Kubora''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kubora-de/kubora-de-2026-12-08T223543.png
security:
- kind: domain-security
  name: Kubora Domain Security
  slug: kubora-de-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kubora-de
tags:
- Self Storage
- Comparison
- Germany
- Real Estate
- Logistics
website: https://kubora.de/
---

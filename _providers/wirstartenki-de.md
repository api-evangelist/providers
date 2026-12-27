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
  href: https://artifacts.apis.io/wirstartenki-de/llms/wirstartenki-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wirstartenki-de-llms.txt
- group: other
  href: https://artifacts.apis.io/wirstartenki-de/hosts/wirstartenki-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wirstartenki-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/wirstartenki-de/vendors/wirstartenki-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wirstartenki-de-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wirstartenki.de/en/nutzungsbedingungen/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wirstartenki.de/en/datenschutz/
- group: company
  title: ''
  type: Blog
  url: https://www.wirstartenki.de/de/blog/
- group: auth
  href: https://artifacts.apis.io/wirstartenki-de/security/wirstartenki-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wirstartenki-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wirstartenki.de/en/
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing the known hosts.
  evidence:
  - status: 405
    url: https://www.wirstartenki.de/mcp
  - status: 200
    url: https://www.wirstartenki.de/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WirStartenKI is an AI management consulting firm that works with founders and CxOs in automotive, energy, and high‑tech sectors to reduce costs using multi‑agent systems. The company positions itself as the world’s first management consulting service powered by AI, offering strategic guidance, cost‑cutting initiatives, and technology integration for innovative enterprises.
image: https://www.wirstartenki.de/static/wsk/img/landing/og-image.4cd53c54fec7.jpg
layout: provider
modified: '2026-11-28'
name: WirStartenKI
nav: Providers
network: true
overview: 'WirStartenKI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Management, Automotive, and Energy.


  WirStartenKI''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 13.2
      score: 7.6
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WirStartenKI Domain Security
  slug: wirstartenki-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wirstartenki-de
tags:
- Artificial Intelligence
- Consulting
- Management
- Automotive
- Energy
- HighTech
website: https://www.wirstartenki.de/en/
---

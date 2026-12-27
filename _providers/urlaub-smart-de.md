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
  href: https://artifacts.apis.io/urlaub-smart-de/llms/urlaub-smart-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urlaub-smart-de-llms.txt
- group: other
  href: https://artifacts.apis.io/urlaub-smart-de/hosts/urlaub-smart-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/urlaub-smart-de-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urlaub-smart.de/de/legal/datenschutz
- group: auth
  href: https://artifacts.apis.io/urlaub-smart-de/security/urlaub-smart-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urlaub-smart-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urlaub-smart.de/
- group: docs
  title: ''
  type: Documentation
  url: https://urlaub-smart.de/de
coverage:
  checked: '2026-11-27'
  detail: No public API contract discovered; MCP endpoint returned 405 Method Not Allowed.
  evidence:
  - status: 405
    url: https://urlaub-smart.de/api/mcp
  reason: not-a-software-company
  state: none
created: '2026-11-27'
description: Urlaub Smart provides a free online holiday planner for Germany, Austria, and Switzerland. Users can select their region and number of vacation days to see optimal bridge days and extended free periods by combining public holidays with weekends. The service offers calendar (ICS) downloads, PDF/WhatsApp sharing, and integrates data from the OpenHolidaysAPI. It operates without charge and targets individuals and businesses planning leave.
image: https://urlaub-smart.de/de/opengraph-image?1a4b0d881ec3bc6e
layout: provider
modified: '2026-11-27'
name: Urlaub Smart
nav: Providers
network: true
overview: 'Urlaub Smart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Holiday Planner, Germany, Austria, and Switzerland.


  Urlaub Smart''s developer surface includes documentation and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    - germany
    - switzerland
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
  previous_composite: 7.7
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
security:
- kind: domain-security
  name: Urlaub Smart Domain Security
  slug: urlaub-smart-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urlaub-smart-de
tags:
- Company
- Holiday Planner
- Germany
- Austria
- Switzerland
website: https://urlaub-smart.de/
---

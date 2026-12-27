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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hememics-biotechnologies/well-known/hememics-biotechnologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hememics-biotechnologies-well-known.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hememics.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.hememics.com/management
- group: other
  href: https://artifacts.apis.io/hememics-biotechnologies/hosts/hememics-biotechnologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hememics-biotechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/hememics-biotechnologies/vendors/hememics-biotechnologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hememics-biotechnologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hememics-biotechnologies/security/hememics-biotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hememics-biotechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hememics.com
coverage:
  checked: '2026-12-23'
  detail: The provider website https://www.hememics.com/ returns HTML but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.hememics.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hememics Biotechnologies, Inc. develops functionalized analyte screening technology (FAST™) for rapid immunoassay‑based screening. Their platform enables multiplexed detection of antibodies and antigens in under an hour, offering a low‑cost, digital readout alternative to traditional ELISA. The company provides kits and readers for research and diagnostic applications, targeting laboratories seeking faster, more flexible screening solutions.
image: https://static.wixstatic.com/media/9ee481_17019908dbe0485ca848b904d6362c70%7Emv2.png/v1/fit/w_2500,h_1330,al_c/9ee481_17019908dbe0485ca848b904d6362c70%7Emv2.png
layout: provider
modified: '2026-12-03'
name: Hememics Biotechnologies
nav: Providers
network: true
overview: Hememics Biotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Diagnostics, Immunoassay, and FAST.
random_paper: 6
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hememics-biotechnologies/hememics-biotechnologies-2026-12-08T214348.png
security:
- kind: domain-security
  name: Hememics Biotechnologies Domain Security
  slug: hememics-biotechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hememics-biotechnologies
tags:
- Company
- Biotechnology
- Diagnostics
- Immunoassay
- FAST
website: https://hememics.com
---

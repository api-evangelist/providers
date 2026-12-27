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
  href: https://artifacts.apis.io/kalelogisticssolutions/llms/kalelogisticssolutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kalelogisticssolutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/kalelogisticssolutions/well-known/kalelogisticssolutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kalelogisticssolutions-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://support.kalelogistics.com/
- group: other
  href: https://artifacts.apis.io/kalelogisticssolutions/hosts/kalelogisticssolutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kalelogisticssolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/kalelogisticssolutions/vendors/kalelogisticssolutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kalelogisticssolutions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kalelogisticssolutions/security/kalelogisticssolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalelogisticssolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kalelogistics.com
coverage:
  checked: '2026-12-19'
  detail: Company website provides no API documentation or spec endpoints.
  evidence:
  - status: 200
    url: https://www.kalelogistics.com
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: Kale Logistics Solutions provides digital trade and cargo platforms that connect airports, ports, customs authorities, freight forwarders, shipping lines, airlines, ground handlers, and other logistics stakeholders. Its product suite includes Airport Cargo Community Systems, Port Community Systems, Digital Trade Corridors, a logistics e‑Marketplace, Freezone Management, e‑Commerce Management (AVSYS), Cargo Ground Handling, Customs Clearance, and Freight Forwarding management tools. The platforms aim to digitise workflows, enable real‑time visibility, and automate documentation across the supply chain.
image: https://static.wixstatic.com/media/4eb884_7353836ce74e4370b8dfec1443a9a352~mv2.png/v1/fill/w_2500,h_1339,al_c/4eb884_7353836ce74e4370b8dfec1443a9a352~mv2.png
layout: provider
modified: '2026-12-04'
name: Kalelogisticssolutions
nav: Providers
network: true
overview: 'Kalelogisticssolutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Airport Cargo Community Systems, Port Community Systems, Digital Trade Corridors, Logistics Marketplace, and Freezone Management.


  Kalelogisticssolutions'' developer surface includes support and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 7.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.62
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kalelogisticssolutions/kalelogisticssolutions-2026-12-08T222342.png
security:
- kind: domain-security
  name: Kalelogisticssolutions Domain Security
  slug: kalelogisticssolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kalelogisticssolutions
tags:
- Airport Cargo Community Systems
- Port Community Systems
- Digital Trade Corridors
- Logistics Marketplace
- Freezone Management
- E-commerce Logistics
- Customs Clearance
- Freight Forwarding
website: https://www.kalelogistics.com
---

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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/ultrasonium/hosts/ultrasonium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ultrasonium-hosts.yml
- group: other
  href: https://artifacts.apis.io/ultrasonium/vendors/ultrasonium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ultrasonium-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ultrasonium/security/ultrasonium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultrasonium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ultrasonium.com/
- group: company
  title: ''
  type: Careers
  url: https://ultrasonium.com/hiring
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ultrasonium/
- group: other
  title: ''
  type: X
  url: https://x.com/ultrasonium
coverage:
  checked: '2026-12-24'
  detail: Ultrasonium is a metals-manufacturing hardware company whose site is a one-page marketing site plus a careers page, with no docs, llms.txt, sitemap or API contract (/docs, /llms.txt, /sitemap.xml all 404; pre-flight contract discovery on ultrasonium.com and api.ultrasonium.com found nothing).
  evidence:
  - status: 200
    url: https://ultrasonium.com/
  - status: 200
    url: https://ultrasonium.com/hiring
  - status: 404
    url: https://ultrasonium.com/docs
  - status: 404
    url: https://ultrasonium.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Ultrasonium is a Y Combinator-backed advanced manufacturing company, based in the Woburn / Cambridge, Massachusetts area, building a next-generation metals manufacturing platform to make difficult metal parts faster, cheaper and more versatile. Its founders come from quantum computing, superconductors, nuclear reactors and aerospace alloy processing. It publishes no developer program, API or machine-readable contract.
image: https://ultrasonium.com/og-image.png
layout: provider
modified: '2026-12-24'
name: Ultrasonium
nav: Providers
network: true
overview: Ultrasonium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Metals, Advanced Manufacturing, and Hardware.
random_paper: 19
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ultrasonium Domain Security
  slug: ultrasonium-domain-security
  summary_line: TLSv1.3
slug: ultrasonium
tags:
- Company
- Manufacturing
- Metals
- Advanced Manufacturing
- Hardware
- Y Combinator
website: https://ultrasonium.com/
---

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
  href: https://artifacts.apis.io/photonium/llms/photonium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photonium-llms.txt
- group: other
  href: https://artifacts.apis.io/photonium/hosts/photonium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photonium-hosts.yml
- group: other
  href: https://artifacts.apis.io/photonium/vendors/photonium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/photonium-vendors.yml
- group: auth
  href: https://artifacts.apis.io/photonium/security/photonium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photonium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photonium.ai/
- group: company
  title: ''
  type: Blog
  url: https://photonium.ai/research
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/photonium-optics
coverage:
  checked: '2026-12-23'
  detail: Photonium sells its optical-design software (Photonium Insight) and consulting through demo and contact forms on photonium.ai; its site, sitemap and llms.txt name no API, SDK, developer docs or MCP server, and no first-party package or GitHub org exists.
  evidence:
  - status: 200
    url: https://photonium.ai/llms.txt
  - status: 200
    url: https://photonium.ai/sitemap.xml
  - status: 308
    url: https://www.photoniumoptics.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Photonium provides optical design automation software called Photonium Insight and expert consulting services for optical engineering. It helps customers design, tolerate, and hand off optical systems for applications such as satellites, machine vision, AR/VR, flow cytometry, quantum computing, UV lighting, and consumer electronics. The software integrates with existing tools like Zemax, CODE V, and CAD, while senior optical engineers review all AI‑generated design choices.
image: https://photonium.ai/og-cover.png
layout: provider
modified: '2026-12-23'
name: Photonium
nav: Providers
network: true
overview: 'Photonium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Optical Design Automation, Engineering Consulting, Satellite Optics, Machine Vision, and AR/VR.


  Photonium''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Photonium Domain Security
  slug: photonium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: photonium
tags:
- Optical Design Automation
- Engineering Consulting
- Satellite Optics
- Machine Vision
- AR/VR
- Quantum Computing
- Consumer Electronics
website: https://photonium.ai/
---

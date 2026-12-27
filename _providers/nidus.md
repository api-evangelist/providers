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
- group: other
  href: https://artifacts.apis.io/nidus/hosts/nidus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nidus-hosts.yml
- group: other
  href: https://artifacts.apis.io/nidus/vendors/nidus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nidus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nidus/security/nidus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nidus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nidus.tech/
- group: company
  title: ''
  type: Newsroom
  url: https://nidus.tech/news
- group: company
  title: ''
  type: Careers
  url: https://nidus.tech/careers
coverage:
  checked: '2026-12-24'
  detail: Nidus is a seed-stage physical AI/robotics company whose nidus.tech site publishes only a thesis, news and careers; robots.txt explicitly disallows /api and /studio (both 404), no api/docs/developers subdomains resolve, the sitemap lists only five marketing URLs, and the site links to no developer portal, documentation, Postman workspace, GitHub organization or MCP surface.
  evidence:
  - status: 200
    url: https://nidus.tech/
  - status: 200
    url: https://nidus.tech/robots.txt
  - status: 200
    url: https://nidus.tech/sitemap.xml
  - status: 404
    url: https://nidus.tech/api
  - status: 404
    url: https://nidus.tech/docs
  - status: 404
    url: https://nidus.tech/developers
  - status: 404
    url: https://nidus.tech/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Nidus (legal entity Nidus Technologies) is a New York-based robotics and physical AI company building embodied intelligence software and AI-powered manufacturing systems to amplify America's industrial capacity. The company develops foundational robotics models and dual-arm coordination capabilities for defense manufacturers and factory operators, with applications including wire assembly, kitting, coordinated subassembly, CNC machine tending, and inbound-to-VLM storage handoff. Nidus is backed by Kleiner Perkins and Costanoa and announced a $30M funding round in November 2026.
image: https://nidus.tech/nidus-link-preview.png
layout: provider
modified: '2026-12-24'
name: Nidus
nav: Providers
network: true
overview: Nidus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Physical AI, Embodied Intelligence, Manufacturing, and Defense Technology.
random_paper: 27
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 8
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
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: unknown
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
  name: Nidus Domain Security
  slug: nidus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nidus
tags:
- Robotics
- Physical AI
- Embodied Intelligence
- Manufacturing
- Defense Technology
- Industrial Automation
- Foundational Robotics Models
- American Dynamism
website: https://nidus.tech/
---

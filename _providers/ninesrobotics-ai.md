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
  href: https://artifacts.apis.io/ninesrobotics-ai/hosts/ninesrobotics-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ninesrobotics-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ninesrobotics-ai/vendors/ninesrobotics-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ninesrobotics-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ninesrobotics-ai/security/ninesrobotics-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninesrobotics-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ninesrobotics.ai/
- group: company
  title: ''
  type: Blog
  url: https://ninesrobotics.ai/blog
coverage:
  checked: '2026-12-24'
  detail: Nines Robotics is a YC Fall 2026 hardware-robotics services company whose only public surface is a one-page Vercel/Next.js marketing site (homepage plus one blog post) with a "Talk to our team" email CTA; no developer portal, docs host, API reference or spec exists, and api.ninesrobotics.ai does not resolve.
  evidence:
  - status: 200
    url: https://ninesrobotics.ai/
  - status: 404
    url: https://ninesrobotics.ai/docs
  - status: 404
    url: https://ninesrobotics.ai/developers
  - status: 404
    url: https://ninesrobotics.ai/openapi.json
  - status: 404
    url: https://ninesrobotics.ai/graphql
  - status: 0
    url: https://api.ninesrobotics.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Nines Robotics builds autonomous robots and the AI models that run them for data centers, providing a robot pit crew that patches fiber across GPU racks during commissioning and keeps live sites running by swapping drives, reseating optics, and restarting servers so operators can bring capacity online faster with fewer errors and less downtime. The San Francisco company is part of Y Combinator's Fall 2026 batch.
image: https://ninesrobotics.ai/icon.svg
layout: provider
modified: '2026-12-24'
name: Nines Robotics
nav: Providers
network: true
overview: 'Nines Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Data Center, and Automation.


  Nines Robotics'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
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
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nines Robotics Domain Security
  slug: ninesrobotics-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: ninesrobotics-ai
tags:
- Company
- Robotics
- Artificial Intelligence
- Data Center
- Automation
- Infrastructure
- Hardware
- Y Combinator
website: https://ninesrobotics.ai/
---

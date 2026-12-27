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
  href: https://artifacts.apis.io/neywa-labs/llms/neywa-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neywa-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/neywa-labs/hosts/neywa-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neywa-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/neywa-labs/vendors/neywa-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/neywa-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neywalabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neywalabs.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blaizzy
- group: auth
  href: https://artifacts.apis.io/neywa-labs/security/neywa-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neywa-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neywalabs.ai
- group: company
  title: ''
  type: Blog
  url: https://neywalabs.ai/blog
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://neywalabs.ai
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Neywa Labs is a local AI company building open‑source, on‑device artificial‑intelligence solutions for Apple devices. Their products include the Nativ Mac app and the mlx‑vlm and mlx‑audio engines, enabling developers to run large language models privately on Apple Silicon.
image: https://www.neywalabs.ai/opengraph-image.png?f57a5045172e1bf1
layout: provider
modified: '2026-12-23'
name: Neywa Labs
nav: Providers
network: true
overview: 'Neywa Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Apple, Open Source, and On-Device.


  Neywa Labs'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neywa Labs Domain Security
  slug: neywa-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neywa-labs
tags:
- Company
- Artificial Intelligence
- Apple
- Open Source
- On-Device
website: https://neywalabs.ai
---

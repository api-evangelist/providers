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
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bilanc/llms/bilanc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bilanc-llms.txt
- group: agent
  href: https://artifacts.apis.io/bilanc/well-known/bilanc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bilanc-well-known.yml
- group: other
  href: https://artifacts.apis.io/bilanc/hosts/bilanc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bilanc-hosts.yml
- group: other
  href: https://artifacts.apis.io/bilanc/vendors/bilanc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bilanc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bilanc/security/bilanc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bilanc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bilanc.co
coverage:
  checked: '2026-12-10'
  detail: The main website returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.bilanc.co
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Bilanc provides engineering intelligence for the AI software development lifecycle, reading every line of code from prompt to production to measure output, bottlenecks, and AI contribution, offering real‑time insights, dashboards and analytics for engineering teams and management.
image: https://bilanc.co/og-image.png
layout: provider
modified: '2026-12-10'
name: Bilanc
nav: Providers
network: true
overview: Bilanc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Engineering, Analytics, and Software-as-a-Service.
random_paper: 17
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bilanc Domain Security
  slug: bilanc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bilanc
tags:
- Company
- Artificial Intelligence
- Engineering
- Analytics
- Software-as-a-Service
website: https://www.bilanc.co
---

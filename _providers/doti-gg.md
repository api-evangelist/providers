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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for D0T1 content creation platform (no public contract discovered)
  name: D0T1 API
  slug: d0t1-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/doti-gg/llms/doti-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doti-gg-llms.txt
- group: auth
  href: https://artifacts.apis.io/doti-gg/well-known/doti-gg-otto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doti-gg-otto-security.txt
- group: agent
  href: https://artifacts.apis.io/doti-gg/well-known/doti-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doti-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/doti-gg/hosts/doti-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doti-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/doti-gg/vendors/doti-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doti-gg-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.doti.gg/
- group: auth
  href: https://artifacts.apis.io/doti-gg/security/doti-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doti-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doti.gg/
created: '2026-11-05'
description: D0T1 (doti.gg) offers automated content creation services, providing research, creation, publishing, and conversion tools that run daily without human recording. The platform targets marketers and creators seeking AI‑driven content generation, with a focus on scalability and ease of use.
image: https://doti.gg/assets/hero-central-viral-v3.webp
layout: provider
modified: '2026-11-05'
name: D0T1
nav: Providers
network: true
overview: D0T1 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Content Generation, Automation, and Marketing.
random_paper: 3
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: D0T1 Domain Security
  slug: doti-gg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: doti-gg
tags:
- Company
- Artificial Intelligence
- Content Generation
- Automation
- Marketing
website: https://doti.gg/
---

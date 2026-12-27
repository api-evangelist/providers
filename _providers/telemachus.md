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
  href: https://artifacts.apis.io/telemachus/hosts/telemachus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telemachus-hosts.yml
- group: other
  href: https://artifacts.apis.io/telemachus/vendors/telemachus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/telemachus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/telemachus/security/telemachus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telemachus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telemachus.io
coverage:
  checked: '2026-12-24'
  detail: telemachus.io is a one-word splash page whose "Enter" leads to portal.telemachus.io, an internal business-unit performance dashboard that redirects every path to a Supabase Auth login ("Ask an administrator to create your user"), with no docs, spec, llms.txt or developer program anywhere.
  evidence:
  - status: 200
    url: https://telemachus.io
  - status: 307
    url: https://portal.telemachus.io/
  - status: 200
    url: https://portal.telemachus.io/login?next=%2F
  - status: 401
    url: https://portal.telemachus.io/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Telemachus is a London-based, Seedcamp-backed venture factory that describes itself as "a machine that makes companies": rather than selling software or buying businesses private-equity style, it recreates existing companies from scratch in an AI-native way. Its public website is a splash page and its portal (portal.telemachus.io) is an internal business-unit performance dashboard behind a login; it publishes no public developer program or API.'
layout: provider
modified: '2026-12-24'
name: Telemachus
nav: Providers
network: true
overview: Telemachus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Builder, Artificial Intelligence, Startups, and London.
random_paper: 27
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Telemachus Domain Security
  slug: telemachus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telemachus
tags:
- Company
- Venture Builder
- Artificial Intelligence
- Startups
- London
- Seedcamp
website: https://telemachus.io
---

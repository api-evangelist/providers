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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/marble-md/well-known/marble-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marble-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/marble-md/hosts/marble-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marble-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/marble-md/vendors/marble-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marble-md-vendors.yml
- group: auth
  href: https://artifacts.apis.io/marble-md/security/marble-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marble-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marble.md/
coverage:
  checked: '2026-11-18'
  detail: The provider's website offers only HTML pages with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://marble.md/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Marble provides an online Markdown editor and collaborative workspace that lets users write, share, and store notes in plain Markdown. It supports real‑time collaboration, AI integration, and export to PDF or other formats, positioning itself as a productivity tool for developers, writers, and teams.
image: https://marble.md/og/marble.png
layout: provider
modified: '2026-11-17'
name: Marble
nav: Providers
network: true
overview: Marble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Markdown, Editor, Collaboration, Productivity, and Artificial Intelligence.
random_paper: 1
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.53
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marble-md/marble-md-2026-12-08T230059.png
security:
- kind: domain-security
  name: Marble Domain Security
  slug: marble-md-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marble-md
tags:
- Markdown
- Editor
- Collaboration
- Productivity
- Artificial Intelligence
website: https://marble.md/
---

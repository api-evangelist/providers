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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/vedaword-com/changelog/vedaword-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vedaword-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/vedaword-com/mcp/vedaword-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vedaword-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/vedaword-com/hosts/vedaword-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vedaword-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vedaword-com/vendors/vedaword-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vedaword-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://vedaword.com/en/help
- group: start
  title: ''
  type: Login
  url: https://vedaword.com/en/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://vedaword.com/en/changelog
- group: auth
  href: https://artifacts.apis.io/vedaword-com/security/vedaword-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vedaword-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vedaword.com/
coverage:
  checked: '2026-11-27'
  detail: MCP server page is HTML with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://vedaword.com/en/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Vedaword is a digital library of Vedic literature offering original Devanāgarī texts, precise transliterations, word‑by‑word analysis, literary translations, and commentary. It provides a searchable interface for scholars and readers to explore scriptures, hymns, and philosophical works across multiple languages, supporting deep study and community engagement.
image: https://vedaword.com/en/opengraph-image?48631322bd950470
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vedaword.com.
  name: Vedaword MCP Server
  slug: vedaword-com-mcp-yml
modified: '2026-11-27'
name: Vedaword
nav: Providers
network: true
overview: 'Vedaword is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vedic, Library, Digital, Literature, and Education.


  Vedaword''s developer surface includes changelog, support, and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 10.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vedaword Domain Security
  slug: vedaword-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vedaword-com
tags:
- Vedic
- Library
- Digital
- Literature
- Education
website: https://vedaword.com/
---

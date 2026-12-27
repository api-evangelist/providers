---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: API documented at https://mdreview.space/docs/ (no machine-readable spec discovered)
  name: mdreview API
  slug: mdreview-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mdreview-space/well-known/mdreview-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mdreview-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/mdreview-space/hosts/mdreview-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mdreview-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/mdreview-space/vendors/mdreview-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mdreview-space-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://mdreview.space/releases/
- group: auth
  href: https://artifacts.apis.io/mdreview-space/security/mdreview-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdreview-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mdreview.space/
- group: docs
  title: ''
  type: Documentation
  url: https://mdreview.space/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://mdreview.space/docs/
coverage:
  checked: '2026-11-18'
  detail: Docs page returns a JavaScript shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://mdreview.space/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: mdreview provides a human-in-the-loop markdown review platform for AI agents. It allows agents to generate markdown drafts such as plans, specifications, or PR summaries, which are then reviewed in a browser with threaded comments. Reviewers can request changes or approve, and the agent receives feedback over HTTP or MCP to revise and iterate until approval. The service offers both local and hosted deployment options, integrates with Claude AI, and requires no account for local use. It aims to keep coding agents from shipping unreviewed output by inserting a review checkpoint.
layout: provider
modified: '2026-11-18'
name: mdreview
nav: Providers
network: true
overview: 'mdreview is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Review, Markdown, Human-in-the-loop, and Automation.


  mdreview''s developer surface includes changelog, documentation, API reference, and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 14.3
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mdreview-space/mdreview-space-2026-12-08T230512.png
security:
- kind: domain-security
  name: mdreview Domain Security
  slug: mdreview-space-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mdreview-space
tags:
- Artificial Intelligence
- Review
- Markdown
- Human-in-the-loop
- Automation
website: https://mdreview.space/
---

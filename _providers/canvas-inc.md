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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/canvas-inc/llms/canvas-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canvas-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/canvas-inc/a2a/canvas-inc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/canvas-inc-a2a.yml
- group: agent
  href: https://artifacts.apis.io/canvas-inc/well-known/canvas-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/canvas-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/canvas-inc/hosts/canvas-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canvas-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/canvas-inc/vendors/canvas-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/canvas-inc-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.canvas.inc/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.canvas.inc/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.canvas.inc/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.canvas.inc/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.canvas.inc/llms.txt
- group: auth
  href: https://artifacts.apis.io/canvas-inc/security/canvas-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canvas-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canvas.inc/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://docs.canvas.inc/mcp
  - status: 200
    url: https://www.canvas.inc/
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Canvas builds AI systems that improve from experience. Canvas Coworker is an AI coworker for long-running GTM and knowledge-work tasks, built to learn from feedback and improve with use. Backed by Y Combinator, Canvas offers a platform for AI‑enhanced productivity and automation across enterprises.
image: https://canvas.inc/opengraph-image?fea1c0988c2856e4
layout: provider
modified: '2026-12-13'
name: Canvas
nav: Providers
network: true
overview: 'Canvas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Productivity, Automation, and Enterprise.


  Canvas'' developer surface includes pricing, getting-started guide, documentation, API reference, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Canvas Domain Security
  slug: canvas-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: canvas-inc
tags:
- Company
- Artificial Intelligence
- Productivity
- Automation
- Enterprise
website: https://www.canvas.inc/
---

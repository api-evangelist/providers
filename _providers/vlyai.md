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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/vlyai/hosts/vlyai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vlyai-hosts.yml
- group: build
  href: https://artifacts.apis.io/vlyai/integrations/vlyai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vlyai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vlyai/vendors/vlyai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vlyai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vlyai/security/vlyai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vlyai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vly.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vly.ai/building-with-vly/welcome
- group: other
  title: ''
  type: Successor
  url: https://freebuff.com/web
coverage:
  checked: '2026-12-24'
  detail: vly.ai's homepage now serves only an 'Acquired by Freebuff' notice moving accounts to freebuff.com/web and cancelling subscriptions; its end-user docs at docs.vly.ai describe the no-code app builder and document no developer API, spec, llms.txt or MCP surface.
  evidence:
  - status: 200
    url: https://vly.ai/
  - status: 200
    url: https://docs.vly.ai/features/database-access
  - status: 404
    url: https://docs.vly.ai/llms.txt
  reason: defunct
  state: none
created: '2026-12-24'
description: 'vly.ai was a Y Combinator-backed AI app builder: an AI agent generated full React + Vite + Convex web applications from natural-language prompts, with a real-time Convex database (dev and prod environments), asset storage, git-based checkpoints, custom domains and one-click hosting. In 2026 vly.ai was acquired by Freebuff; its site now directs users to Freebuff Web, existing subscriptions were cancelled, and it never published a developer API.'
image: https://vly.ai/landing/landmarks.jpeg
layout: provider
modified: '2026-12-24'
name: vly.ai
nav: Providers
network: true
overview: 'vly.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, App Builder, No-Code, and Web Development.


  vly.ai''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: vly.ai Plans Pricing
  plan_count: 0
  slug: vlyai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: vly.ai Rate Limits
  slug: vlyai-rate-limits
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.57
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
    developer_ergonomics: 9.3
    discoverability: 48.2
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
  name: vly.ai Domain Security
  slug: vlyai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vlyai
tags:
- Company
- Artificial Intelligence
- App Builder
- No-Code
- Web Development
- Y Combinator
- Acquired
website: https://vly.ai
---

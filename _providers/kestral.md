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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kestral.team/
- group: agent
  href: https://artifacts.apis.io/kestral/llms/kestral-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kestral-llms.txt
- group: agent
  href: https://artifacts.apis.io/kestral/well-known/kestral-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kestral-well-known.yml
- group: other
  href: https://artifacts.apis.io/kestral/hosts/kestral-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kestral-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kestral.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kestral.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://kestral.ai/blog
- group: auth
  href: https://artifacts.apis.io/kestral/security/kestral-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kestral-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kestral/security/kestral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kestral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kestral.ai
coverage:
  checked: '2026-12-18'
  detail: The provider's API endpoints return HTML shells instead of OpenAPI specifications.
  evidence:
  - status: 200
    url: https://app.kestral.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Kestral provides an AI‑driven project memory platform called Project Brain that keeps documentation, tasks, and AI agents in sync. It enables teams to coordinate Claude Code, Codex, and Claude Cowork over the Model Context Protocol (MCP), reducing AI slop and accelerating product development. The platform offers features like real‑time collaboration, AI‑enhanced task management, and seamless integration with popular AI models, aiming to improve workflow efficiency for modern product teams.
image: https://storage.googleapis.com/kestral-marketing-site/assets/landing/TOP.png
layout: provider
modified: '2026-12-18'
name: Kestral
nav: Providers
network: true
overview: 'Kestral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Project Management, Collaboration, Productivity, and Company.


  Kestral''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kestral Domain Security
  slug: kestral-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Kestral Trust Center
  slug: kestral-trust-center
  summary_line: SOC 2
slug: kestral
tags:
- Artificial Intelligence
- Project Management
- Collaboration
- Productivity
- Company
website: https://kestral.ai
---

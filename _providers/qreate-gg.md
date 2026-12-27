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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Qreate platform, documented at Qreate Docs.
  name: Qreate API
  slug: qreate-api
artifact_total: 4
asyncapis:
- description: ''
  name: Qreate Gg Webhooks
  slug: qreate-gg-webhooks
common:
- group: design
  href: https://artifacts.apis.io/qreate-gg/asyncapi/qreate-gg-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qreate-gg-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/qreate-gg/security/qreate-gg-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/qreate-gg-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/qreate-gg/llms/qreate-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qreate-gg-llms.txt
- group: auth
  href: https://artifacts.apis.io/qreate-gg/well-known/qreate-gg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qreate-gg-security.txt
- group: agent
  href: https://artifacts.apis.io/qreate-gg/well-known/qreate-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qreate-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/qreate-gg/hosts/qreate-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qreate-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/qreate-gg/vendors/qreate-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qreate-gg-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qreate.gg/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qreate.gg/
- group: auth
  href: https://artifacts.apis.io/qreate-gg/security/qreate-gg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qreate-gg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qreate-gg/security/qreate-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qreate-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qreate.gg/
created: '2026-11-22'
description: Qreate enables Discord communities to manage bot-driven workflows by proposing channel, role, and automation changes for approval. Users can describe their server needs, review suggested configurations, and approve changes before they are applied, streamlining moderation and community management.
layout: provider
modified: '2026-11-22'
name: Qreate
nav: Providers
network: true
overview: 'Qreate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Discord, Bot, Automation, and Community.


  The Qreate catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Qreate''s developer surface includes getting-started guide, documentation, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 23.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qreate Domain Security
  slug: qreate-gg-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Qreate Vulnerability Disclosure
  slug: qreate-gg-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: qreate-gg
tags:
- Company
- Discord
- Bot
- Automation
- Community
- Workflows
website: https://qreate.gg/
---

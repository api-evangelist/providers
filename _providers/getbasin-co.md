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
    consent_identity: deployed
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/getbasin-co/security/getbasin-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getbasin-co-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/getbasin-co/llms/getbasin-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbasin-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/getbasin-co/well-known/getbasin-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getbasin-co-security.txt
- group: agent
  href: https://artifacts.apis.io/getbasin-co/well-known/getbasin-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbasin-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbasin-co/hosts/getbasin-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbasin-co-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://getbasin.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbasin.co/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://getbasin.co/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://getbasin.co/setup/claude
- group: auth
  href: https://artifacts.apis.io/getbasin-co/security/getbasin-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getbasin-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getbasin-co/security/getbasin-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbasin-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbasin.co/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://getbasin.co/mcp
  - status: 200
    url: https://getbasin.co/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Basin is an AI‑powered assistant that completes work across companies and platforms. It offers a multiplayer AI experience, connecting tools and services to automate tasks. The platform positions itself as a connector rather than a traditional assistant, emphasizing five core positions and clarifying what it is not. Basin provides a shared context for AI tools, enabling seamless workflow completion for users.
layout: provider
modified: '2026-11-09'
name: Basin
nav: Providers
network: true
overview: 'Basin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Assistant, Automation, Productivity, and Collaboration.


  Basin''s developer surface includes support, documentation, getting-started guide, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getbasin-co/getbasin-co-2026-12-08T211955.png
security:
- kind: domain-security
  name: Basin Domain Security
  slug: getbasin-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Basin Vulnerability Disclosure
  slug: getbasin-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getbasin-co
tags:
- Artificial Intelligence
- Assistant
- Automation
- Productivity
- Collaboration
website: https://getbasin.co/
---

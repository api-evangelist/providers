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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for DripRaven messaging platform, enabling programmatic access to campaigns, contacts and messaging channels.
  name: DripRaven API
  slug: dripraven-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dripraven-com/llms/dripraven-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dripraven-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dripraven-com/well-known/dripraven-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dripraven-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dripraven-com/hosts/dripraven-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dripraven-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/dripraven-com/packages/dripraven-com-packages.yml
  title: ''
  type: SDKs
  url: packages/dripraven-com-packages.yml
- group: build
  href: https://artifacts.apis.io/dripraven-com/packages/dripraven-com-packages.yml
  title: ''
  type: Packages
  url: packages/dripraven-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dripraven.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dripraven.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://dripraven.com/blog
- group: auth
  href: https://artifacts.apis.io/dripraven-com/security/dripraven-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dripraven-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dripraven.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.dripraven.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://app.dripraven.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://dripraven.com/#pricing
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dripraven.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-06'
  detail: API endpoints require authentication, preventing public contract discovery.
  evidence:
  - status: 0
    url: https://api.dripraven.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-05'
description: DripRaven provides AI‑powered messaging campaign tools, enabling WhatsApp, SMS and future channels directly from AI assistants like ChatGPT and Claude. Users can import contacts, build segments, and launch campaigns via chat, with a focus on seamless integration and automation.
image: https://dripraven.com/opengraph-image?1b41765b58d8e584
layout: provider
modified: '2026-11-05'
name: DripRaven
nav: Providers
network: true
overview: 'DripRaven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, Artificial Intelligence, Automation, WhatsApp, and ChatGPT.


  DripRaven''s developer surface includes engineering blog, getting-started guide, pricing, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DripRaven Domain Security
  slug: dripraven-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: dripraven-com
tags:
- Messaging
- Artificial Intelligence
- Automation
- WhatsApp
- ChatGPT
website: https://dripraven.com/
---

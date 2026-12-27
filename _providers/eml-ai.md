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
api_count: 1
apis:
- description: Filtered email service API for AI agents, providing endpoints to manage addresses, forward email, and interact via MCP.
  name: eml.ai API
  slug: eml-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/eml-ai/hosts/eml-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eml-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eml.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://eml.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eml.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.eml.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eml-ai
- group: docs
  title: ''
  type: Documentation
  url: https://eml.ai/docs
- group: auth
  href: https://artifacts.apis.io/eml-ai/security/eml-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eml-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eml.ai/
coverage:
  checked: '2026-11-06'
  detail: Docs are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://eml.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: eml.ai provides a filtered email service for AI agents, allowing them to read forwarded messages without accessing the full inbox. The platform forwards selected emails to private aliases and connects them to AI agents over MCP, ensuring privacy and control. Users can choose which messages to share, with plans ranging from free trial to paid tiers.
image: https://media.eml.ai/og/card.55f7ebb2e7d0.png
layout: provider
modified: '2026-11-06'
name: em[ai]l
nav: Providers
network: true
overview: 'em[ai]l is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Artificial Intelligence, Privacy, Filtering, and Software-as-a-Service.


  em[ai]l''s developer surface includes documentation and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: em[ai]l Domain Security
  slug: eml-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eml-ai
tags:
- Email
- Artificial Intelligence
- Privacy
- Filtering
- Software-as-a-Service
website: https://eml.ai/
---

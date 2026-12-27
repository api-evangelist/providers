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
  href: https://artifacts.apis.io/brainfeather-com/llms/brainfeather-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brainfeather-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/brainfeather-com/well-known/brainfeather-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brainfeather-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/brainfeather-com/hosts/brainfeather-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainfeather-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/brainfeather-com/vendors/brainfeather-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brainfeather-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brainfeather.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brainfeather.com/privacy
- group: auth
  href: https://artifacts.apis.io/brainfeather-com/security/brainfeather-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainfeather-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brainfeather.com/
- group: commercial
  href: https://artifacts.apis.io/brainfeather-com/terms/brainfeather-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brainfeather-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brainfeather-com/privacy/brainfeather-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brainfeather-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brainfeather-com/eligibility/brainfeather-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brainfeather-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brainfeather-com/ai-preferences/brainfeather-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brainfeather-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brainfeather-com/data-license/brainfeather-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brainfeather-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://brainfeather.com/mcp
  - status: 200
    url: https://brainfeather.com/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Brainfeather provides a long-term memory layer for AI coding agents, capturing durable facts about projects such as stack, conventions, and decisions, and making them available to Claude Code, Cursor and other agents on subsequent runs. This service helps avoid starting from zero each session, offering background fact capture without added latency, shared across connected clients, and includes a Model Context Protocol (MCP) server. Currently in early development and free while in beta.
image: https://brainfeather.com/opengraph-image
layout: provider
modified: '2026-11-02'
name: Brainfeather
nav: Providers
network: true
overview: Brainfeather is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Agents, and MCP.
random_paper: 23
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brainfeather-com/brainfeather-com-2026-12-08T194742.png
security:
- kind: domain-security
  name: Brainfeather Domain Security
  slug: brainfeather-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: brainfeather-com
tags:
- Company
- Artificial Intelligence
- Memory
- Agents
- MCP
- Beta
website: https://brainfeather.com/
---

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
- description: API for Kettle Logic services tier
  name: Kettle Logic API
  slug: kettle-logic
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/kettlelogic-com/conformance/kettlelogic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kettlelogic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kettlelogic-com/llms/kettlelogic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kettlelogic-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kettlelogic-com/hosts/kettlelogic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kettlelogic-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://kettlelogic.com/security/
- group: auth
  href: https://artifacts.apis.io/kettlelogic-com/security/kettlelogic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kettlelogic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kettlelogic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kettlelogic.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kettlelogic.com/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://kettlelogic.com/discover
- group: operate
  title: ''
  type: Support
  url: https://kettlelogic.com/contact
- group: company
  title: ''
  type: Blog
  url: https://kettlelogic.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kettlelogic-com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kettlelogic.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kettlelogic.com/privacy/
created: '2026-11-13'
description: Kettle Logic is a boutique partner delivering custom software, intelligent workflows, and agentic AI for B2B operations. They build governed AI agents that automate operational busywork such as reconciliation, exception triage, and catalog QA, providing real‑time decision support and escalation. The platform offers MCP‑native capabilities, live dashboards, and a developer API for integration, targeting retailers, industrial manufacturers, and food‑service operators.
image: https://kettlelogic.com/og.jpg
layout: provider
modified: '2026-11-13'
name: Kettle Logic
nav: Providers
network: true
overview: 'Kettle Logic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, MCP, B2B, and Automation.


  Kettle Logic''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 17.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 26.7
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kettlelogic-com/kettlelogic-com-2026-12-08T222646.png
security:
- kind: domain-security
  name: Kettle Logic Domain Security
  slug: kettlelogic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kettlelogic-com
tags:
- Artificial Intelligence
- MCP
- B2B
- Automation
website: https://kettlelogic.com/
---

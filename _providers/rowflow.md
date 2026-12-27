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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/rowflow/hosts/rowflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rowflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/rowflow/vendors/rowflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rowflow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rowflow/security/rowflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rowflow.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rowflow
coverage:
  checked: '2026-12-23'
  detail: rowflow.ai answers every path (/docs, /pricing, /llms.txt, /sitemap.xml) with the same "RowFlow — Coming Soon / Under construction" placeholder, docs./app./api.rowflow.ai do not resolve, and github.com/rowflow has no public repositories, so the pre-launch YC S25 form-to-conversation startup publishes no API, docs or contract.
  evidence:
  - status: 200
    url: https://rowflow.ai
  - status: 200
    url: https://rowflow.ai/docs
  - status: 200
    url: https://github.com/rowflow
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'RowFlow is a New York City startup (Y Combinator Summer 2025) building a platform that replaces web forms with AI-powered conversations run over text message, Slack or embedded chat: an existing form is converted into a guided conversational flow that follows up automatically and returns structured data. Its website rowflow.ai is currently an under-construction placeholder and it publishes no public API, developer documentation or SDKs.'
layout: provider
modified: '2026-12-23'
name: RowFlow
nav: Providers
network: true
overview: RowFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Forms, Conversational AI, Workflow Automation, and Chat.
random_paper: 24
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.55
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RowFlow Domain Security
  slug: rowflow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rowflow
tags:
- Company
- Forms
- Conversational AI
- Workflow Automation
- Chat
- Artificial Intelligence
- B2B
website: https://rowflow.ai
---

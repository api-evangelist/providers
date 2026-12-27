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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kavara AI provides a discovery platform with a developer portal at https://kavara.ai/.
  name: Kavara AI API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kavara-ai/llms/kavara-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kavara-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/kavara-ai/hosts/kavara-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kavara-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kavara-ai/vendors/kavara-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kavara-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kavara.ai/privacy.html
- group: start
  title: ''
  type: Login
  url: https://kavara.ai/login
- group: auth
  href: https://artifacts.apis.io/kavara-ai/security/kavara-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kavara-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kavara.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kavara.ai/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://kavara.ai/data-fit.html
coverage:
  checked: '2026-11-13'
  detail: Documentation page exists but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://kavara.ai/docs.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kavara AI provides a discovery platform that surfaces unidentified data phenomena using its Kirk engine. It enables users to explore relationships, patterns, and anomalies in datasets without requiring credit cards, offering a no‑code interface for data scientists and analysts to investigate synthetic and real‑world data insights.
layout: provider
modified: '2026-11-13'
name: Kavara AI
nav: Providers
network: true
overview: 'Kavara AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence as a Service, Data Discovery, Developer Platform, and Machine Learning.


  Kavara AI''s developer surface includes documentation, getting-started guide, and 7 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 13.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kavara-ai/kavara-ai-2026-12-08T222516.png
security:
- kind: domain-security
  name: Kavara AI Domain Security
  slug: kavara-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: kavara-ai
tags:
- Artificial Intelligence as a Service
- Data Discovery
- Developer Platform
- Machine Learning
website: https://kavara.ai/
---

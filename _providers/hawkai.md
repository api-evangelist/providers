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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/hawkai/hosts/hawkai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hawkai-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://hawkai.com/accounts/login/?re=/cb/trends/
- group: auth
  href: https://artifacts.apis.io/hawkai/security/hawkai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hawkai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hawkai.com
coverage:
  checked: '2026-12-03'
  detail: No machine‑readable API contract (OpenAPI/GraphQL/AsyncAPI) was found despite public documentation pages.
  evidence:
  - status: 200
    url: https://hawkai.com/start
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hawkai provides a macro research platform that automates the collection, summarization, and analysis of central bank monetary policy communications. The service streams low‑latency transcriptions of press conferences, aggregates global central bank speeches, and offers instant comparisons of policy statements. By leveraging real‑time captioning and AI‑driven sentiment analysis, Hawkai delivers insights up to seconds before newswire headlines, helping market participants react faster to policy changes.
layout: provider
modified: '2026-12-03'
name: Hawkai
nav: Providers
network: true
overview: Hawkai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Monetary Policy and Real-Time Transcription.
random_paper: 29
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hawkai/hawkai-2026-12-08T214002.png
security:
- kind: domain-security
  name: Hawkai Domain Security
  slug: hawkai-domain-security
  summary_line: TLSv1.2
slug: hawkai
tags:
- Monetary Policy
- Real-Time Transcription
website: https://hawkai.com
---

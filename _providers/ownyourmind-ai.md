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
- description: API reference for Own Your Mind platform
  name: Own Your Mind API
  slug: own-your-mind-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ownyourmind-ai/llms/ownyourmind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ownyourmind-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ownyourmind-ai/hosts/ownyourmind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ownyourmind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ownyourmind-ai/vendors/ownyourmind-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ownyourmind-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ownyourmind-ai/security/ownyourmind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ownyourmind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ownyourmind.ai/
- group: company
  title: ''
  type: About
  url: https://ownyourmind.ai/about/
- group: other
  title: ''
  type: Disclaimer
  url: https://ownyourmind.ai/disclaimer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ownyourmind.ai/privacy/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's API hosts.
  evidence:
  - status: 404
    url: https://api.ownyourmind.ai/openapi.json
  - status: 403
    url: https://app.ownyourmind.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Own Your Mind is an independent research platform covering decentralised AI. It provides sovereignty‑first analysis, tokenomics data, project reviews, and hands‑on tutorials without sponsors. The site offers a data layer with signed claim checks, an integrity board, and live on‑chain trackers, aiming to empower participants to run and evaluate decentralized AI infrastructure.
image: https://ownyourmind.ai/images/hero-network.webp
layout: provider
modified: '2026-11-20'
name: Own Your Mind
nav: Providers
network: true
overview: Own Your Mind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Decentralized AI, Research, Sovereignty, Tokenomics, and Open Source.
random_paper: 34
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Own Your Mind Domain Security
  slug: ownyourmind-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ownyourmind-ai
tags:
- Decentralized AI
- Research
- Sovereignty
- Tokenomics
- Open Source
website: https://ownyourmind.ai/
---

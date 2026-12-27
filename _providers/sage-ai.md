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
  href: https://artifacts.apis.io/sage-ai/hosts/sage-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sage-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sage-ai/security/sage-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sage-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sage-ai.dev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sage-ai-dev
coverage:
  checked: '2026-12-23'
  detail: sage-ai.dev, the site YC still lists for Sage AI, answers Cloudflare 525 on www and no response on the apex or app.sage-ai.dev, Wayback shows it 404 since Nov 2024 and a parked /lander redirect in Feb 2026, and the last live snapshot (Aug 2024) advertised only a web app and GitHub App with no API or developer docs.
  evidence:
  - status: 525
    url: https://www.sage-ai.dev
  - status: 0
    url: https://sage-ai.dev
  - status: 0
    url: https://app.sage-ai.dev
  - status: 200
    url: https://web.archive.org/web/20260207095805id_/http://sage-ai.dev/
  - status: 200
    url: https://github.com/sage-ai-dev
  reason: defunct
  state: none
created: '2026-12-23'
description: 'Sage AI was a Y Combinator (Winter 2023) San Francisco developer-tools startup that built a self-generating, self-maintaining knowledge base for source code: it integrated with source control, built a symbol-level graph of functions, classes and types, and used LLMs to generate and refresh documentation, walkthroughs and an in-built codebase chat. It shipped as a web app and a GitHub App and never published a public developer API. Its website stopped serving in late 2024, was a parked lander page by early 2026, and no longer answers, so the company appears defunct.'
layout: provider
modified: '2026-12-23'
name: Sage AI
nav: Providers
network: true
overview: Sage AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, AI Assistant, Code Documentation, and Knowledge Base.
random_paper: 23
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 17.9
      score: 2.8
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.82
  coverage:
    artifact_dirs: 5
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
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sage AI Domain Security
  slug: sage-ai-domain-security
  summary_line: DMARC
slug: sage-ai
tags:
- Company
- Developer Tools
- AI Assistant
- Code Documentation
- Knowledge Base
- Software-as-a-Service
- B2B
website: https://sage-ai.dev
---

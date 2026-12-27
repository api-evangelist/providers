---
access_model:
  confidence: low
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.conifer.build/models/
- group: commercial
  href: https://artifacts.apis.io/conifer/plans/conifer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conifer-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ConiferKit/sage/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/ConiferKit/sage/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ConiferKit/sage/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/conifer/security/conifer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conifer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conifer.build
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConiferKit
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ConiferKit/sage
- group: other
  title: ''
  type: Download
  url: https://github.com/ConiferKit/sage/releases/latest
- group: other
  title: ''
  type: X
  url: https://x.com/coniferbuild
- group: build
  href: https://artifacts.apis.io/conifer/packages/conifer-packages.yml
  title: ''
  type: Packages
  url: packages/conifer-packages.yml
- group: operate
  href: https://artifacts.apis.io/conifer/changelog/conifer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conifer-changelog.yml
- group: agent
  href: https://artifacts.apis.io/conifer/llms/conifer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conifer-llms.txt
created: '2026-07-17'
description: Conifer (YC S26) builds Sage, a local-first AI runtime and workspace that runs models entirely on your own machine. Its inference engine is written from scratch in Rust, reaching up to 60% faster decode than llama.cpp on Apple Silicon, and pairs an editor, integrated terminal, file viewers, and an agent runtime inside a kernel-level sandbox so tool calls only touch what you allow. Conifer routes each request to the cheapest capable model, starting with free on-device inference and falling back to cloud only when needed, cutting AI spend by up to 80%. The desktop app ships as Juniper for macOS, Windows, and Linux with no accounts, no telemetry, and no cloud dependency. Conifer is proprietary and distributed as compiled binaries; it currently exposes no public web API.
image: https://raw.githubusercontent.com/ConiferKit/sage/main/assets/sage-banner-light.png
layout: provider
modified: '2026-07-18'
name: Conifer
nav: Providers
network: true
overview: 'Conifer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Local AI, Inference, and LLM.


  Conifer''s developer surface includes pricing, changelog, and 12 more developer resources.'
plans:
- name: Conifer Plans Pricing
  plan_count: 8
  slug: conifer-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 16.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conifer/conifer-2026-07-25T210259.png
security:
- kind: domain-security
  name: Conifer Domain Security
  slug: conifer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conifer
tags:
- Company
- Artificial Intelligence
- Local AI
- Inference
- LLM
- Developer Tools
- Model Routing
- Desktop Application
- Privacy
- Rust
website: https://conifer.build
---

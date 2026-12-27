---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/protoflow-ai/plans/protoflow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/protoflow-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/protoflow-ai/changelog/protoflow-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/protoflow-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/protoflow-ai/llms/protoflow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/protoflow-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/protoflow-ai/hosts/protoflow-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/protoflow-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/protoflow-ai/integrations/protoflow-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/protoflow-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/protoflow-ai/vendors/protoflow-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/protoflow-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/protoflow-ai/packages/protoflow-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/protoflow-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/protoflow-ai/packages/protoflow-ai-packages.yml
  title: ''
  type: Packages
  url: packages/protoflow-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/protoflow-ai/security/protoflow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protoflow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.protoflow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.protoflow.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.protoflow.ai/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.protoflow.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.protoflow.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.protoflow.ai/login?redirect=%2Fdashboard
- group: operate
  title: ''
  type: Support
  url: https://www.protoflow.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/protoflow-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://www.protoflow.ai/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.protoflow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.protoflow.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.protoflow.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: ProtoFlow ships a desktop PCB design app whose AI runs on its own hosted service inside the app; its docs, llms.txt and GitHub repo describe no public web API, no OpenAPI and no standalone MCP endpoint or install (Max mode passes its tools to a linked Claude Code or Codex per run).
  evidence:
  - status: 200
    url: https://www.protoflow.ai/docs/settings
  - status: 200
    url: https://www.protoflow.ai/llms.txt
  - status: 200
    url: https://github.com/protoflow-ai/protoflow
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: ProtoFlow (ProtoFlow LLC, Austin, Texas; Y Combinator-backed) makes free AI-native PCB design software, a desktop app for Windows, macOS and Linux that takes a circuit board from a plain-language description to an AI-drafted schematic, PCB layout with an auto-router, SPICE simulation and Gerber, drill, BOM and CPL files, reading and writing KiCad, Altium and EAGLE projects. It publishes no public web API; its AI runs on a hosted service inside the app, and paid plans raise AI usage limits.
image: https://www.protoflow.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: ProtoFlow
nav: Providers
network: true
overview: 'ProtoFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include PCB Design, Artificial Intelligence, Hardware Engineering, electronics simulation, and Manufacturing files.


  ProtoFlow''s developer surface includes changelog, documentation, getting-started guide, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: ProtoFlow Plans Pricing
  plan_count: 5
  slug: protoflow-ai-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 29.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 33.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProtoFlow Domain Security
  slug: protoflow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: protoflow-ai
tags:
- PCB Design
- Artificial Intelligence
- Hardware Engineering
- electronics simulation
- Manufacturing files
- Electronic Design Automation
- Desktop Software
website: https://www.protoflow.ai/
---

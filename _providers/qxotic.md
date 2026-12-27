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
api_count: 1
apis:
- description: AI inference platform for JVM, offering LLMs, vision, embeddings, and TTS via Java libraries.
  name: Quixotic AI API
  slug: quixotic-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/qxotic/hosts/qxotic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qxotic-hosts.yml
- group: other
  href: https://artifacts.apis.io/qxotic/vendors/qxotic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qxotic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qxotic/security/qxotic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qxotic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qxotic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://qxotic.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://qxotic.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://qxotic.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qxoticai
created: '2026-10-18'
description: Quixotic AI builds modular AI components for the Java Virtual Machine, offering inference, tokenization, and tensor engines that run directly in Java applications. Their platform enables developers to integrate large language model capabilities, fast matrix multiplication, and customizable tokenizers into JVM-based services, emphasizing AI sovereignty and on‑premise deployment. The company provides open‑source libraries, benchmarks, and examples to help users deploy AI in a jar without external cloud dependencies.
image: https://qxotic.ai/og.jpg
layout: provider
modified: '2026-10-18'
name: Quixotic AI
nav: Providers
network: true
overview: 'Quixotic AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, JVM, Open Source, and Modular.


  Quixotic AI''s developer surface includes documentation, API reference, getting-started guide, and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qxotic/qxotic-2026-11-03T141852.png
security:
- kind: domain-security
  name: Quixotic AI Domain Security
  slug: qxotic-domain-security
  summary_line: TLSv1.3
slug: qxotic
tags:
- Company
- Artificial Intelligence
- JVM
- Open Source
- Modular
website: https://qxotic.ai/
---

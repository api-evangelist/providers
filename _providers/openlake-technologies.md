---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    cli: half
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted inference API behind the OpenLake platform console, serving open models and the Lake Ultra R1 classification model with API-key authentication. No public API reference is published; keys and do
  name: OpenLake Inference Platform API
  slug: inference-platform
- description: Self-hosted S3-compatible API served by the open-source openlaked server, used with any S3 client (for example the aws CLI with --endpoint-url) to store and list buckets and objects such as model chec
  name: OpenLake S3-Compatible Object Store
  slug: openlake-s3
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/openlake-technologies/plans/openlake-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openlake-technologies-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/openlake-technologies/cli/openlake-technologies-cli.yml
  title: ''
  type: CLI
  url: cli/openlake-technologies-cli.yml
- group: operate
  href: https://artifacts.apis.io/openlake-technologies/changelog/openlake-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openlake-technologies-changelog.yml
- group: design
  href: https://artifacts.apis.io/openlake-technologies/conformance/openlake-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openlake-technologies-conformance.yml
- group: other
  href: https://artifacts.apis.io/openlake-technologies/hosts/openlake-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openlake-technologies-hosts.yml
- group: build
  href: https://artifacts.apis.io/openlake-technologies/integrations/openlake-technologies-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openlake-technologies-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openlake-technologies/vendors/openlake-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openlake-technologies-vendors.yml
- group: build
  href: https://artifacts.apis.io/openlake-technologies/packages/openlake-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/openlake-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/openlake-technologies/packages/openlake-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/openlake-technologies-packages.yml
- group: auth
  href: https://artifacts.apis.io/openlake-technologies/security/openlake-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlake-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openlakehq.com
- group: company
  title: ''
  type: Blog
  url: https://openlakehq.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openlake-project
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/openlake-project/openlake/tree/main/docs
- group: start
  title: ''
  type: Login
  url: https://platform.theopenlake.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theopenlake.com/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theopenlake.com/terms/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openlake-technologies
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/TNXqVSnP6x
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/TNXqVSnP6x
- group: commercial
  title: ''
  type: Pricing
  url: https://openlakehq.com/blog/introducing-lake-ultra-r1
created: '2026-12-09'
description: OpenLake Technologies (legal entity Concierge AI, Inc., Delaware; Y Combinator-backed) builds inference infrastructure for LLM workloads. It runs a hosted inference platform (platform.theopenlake.com) that serves open models such as DeepSeek, Kimi, Qwen and Llama plus its own Lake Ultra R1 classification model, with KV-cache reuse, automatic model selection, sandboxes and web search, and it maintains OpenLake, an Apache-2.0 Rust storage engine that pools GPU-node memory as a distributed KV cache for vLLM and serves an S3-compatible object store for training checkpoints.
image: https://openlakehq.com/assets/openlake/full-paper-refresh/hero.png
layout: provider
modified: '2026-12-09'
name: OpenLake Technologies
nav: Providers
network: true
overview: 'OpenLake Technologies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Inference, LLM, and KV Cache.


  OpenLake Technologies'' developer surface includes CLI, changelog, engineering blog, documentation, support, pricing, and 15 more developer resources.'
plans:
- name: OpenLake Technologies Plans Pricing
  plan_count: 1
  slug: openlake-technologies-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: OpenLake Technologies Rate Limits
  slug: openlake-technologies-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 28.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 28.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenLake Technologies Domain Security
  slug: openlake-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openlake-technologies
tags:
- Company
- Artificial Intelligence
- Inference
- LLM
- KV Cache
- Object Storage
- S3 Compatible
- Open Source
- GPU
website: https://openlakehq.com
---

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
    rate_limit_signal: documented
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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/poplarml/hosts/poplarml-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poplarml-hosts.yml
- group: other
  href: https://artifacts.apis.io/poplarml/vendors/poplarml-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poplarml-vendors.yml
- group: auth
  href: https://artifacts.apis.io/poplarml/security/poplarml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poplarml-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://poplarml.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PoplarML
coverage:
  checked: '2026-12-23'
  detail: poplarml.com's CloudFront origin bucket (poplarml.com-content) no longer exists, so every path returns an S3 NoSuchBucket 404 behind a TLS certificate that expired 2025-02-07, the PoplarML GitHub org holds zero public repos, and the site's docs were only ever 'Coming soon'.
  evidence:
  - status: 301
    url: http://poplarml.com
  - status: 404
    url: https://poplarml.com/
  - status: 404
    url: https://poplarml.com/docs
  - status: 200
    url: https://api.github.com/orgs/PoplarML
  reason: defunct
  state: none
created: '2026-12-23'
description: PoplarML was a Y Combinator Winter 2023 company from San Francisco that let teams deploy any machine learning model (TensorFlow, PyTorch or JAX) to a fleet of GPUs as a ready-to-use, scalable REST API endpoint with one command through a CLI tool. Its public documentation was only ever marked 'Coming soon', and the poplarml.com site now serves an S3 NoSuchBucket error behind a TLS certificate that expired in February 2025.
layout: provider
modified: '2026-12-23'
name: PoplarML
nav: Providers
network: true
overview: PoplarML is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Machine Learning, Model Deployment, Inference, and GPU.
plans:
- name: PoplarML Plans Pricing
  plan_count: 0
  slug: poplarml-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: PoplarML Rate Limits
  slug: poplarml-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PoplarML Domain Security
  slug: poplarml-domain-security
  summary_line: DMARC
slug: poplarml
tags:
- Company
- Machine Learning
- Model Deployment
- Inference
- GPU
- MLOps
- Defunct
website: http://poplarml.com
---

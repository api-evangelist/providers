---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    cli: quarter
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Open-source Python library for building distributed stream processing dataflows. Provides bytewax.dataflow, bytewax.operators (including windowing), bytewax.inputs, bytewax.outputs, and a connectors p
  name: Bytewax Python Library
  slug: python-library
- description: Built-in connector modules for integrating Bytewax dataflows with external systems, including Kafka (with operators and serialization submodules), files, stdio, and demo sources. Custom connectors are
  name: Bytewax Connectors
  slug: connectors
- description: 'Self-hosted control plane for securely building, deploying, and scaling Bytewax workloads on Kubernetes. Managed through the waxctl CLI and Helm chart, with deployment options including AWS, GCP, and '
  name: Bytewax Platform
  slug: platform
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/bytewax/plans/bytewax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bytewax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bytewax/rate-limits/bytewax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bytewax-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bytewax/finops/bytewax-finops.yml
  title: ''
  type: FinOps
  url: finops/bytewax-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bytewax/bytewax/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/bytewax/bytewax/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bytewax/bytewax/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bytewax/bytewax/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bytewax/bytewax/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/bytewax/security/bytewax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bytewax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bytewax.io
- group: start
  title: ''
  type: Portal
  url: https://docs.bytewax.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bytewax.io
- group: commercial
  title: ''
  type: Pricing
  url: https://bytewax.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://bytewax.io/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/bytewax
- group: other
  title: ''
  type: Repository
  url: https://github.com/bytewax/bytewax
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/bytewax/
- group: other
  title: ''
  type: Products
  url: https://bytewax.io/products
- group: build
  title: ''
  type: Examples
  url: https://docs.bytewax.io/guide/getting-started/index.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bytewax.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bytewax.io/privacy-policy
- group: operate
  title: ''
  type: Community
  url: https://bytewax.io/slack
- group: commercial
  href: https://artifacts.apis.io/bytewax/terms/bytewax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bytewax-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/bytewax/data-license/bytewax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bytewax-data-license.yml
created: '2026-05-23'
description: Bytewax is a Python-native distributed stream processing framework built on a Rust runtime. Developers define dataflows using the bytewax.dataflow API, composing operators (map, filter, reduce, joins, windowing) over connectors for Kafka, files, stdio, demos, and custom sources/sinks. The Bytewax Platform layers a self-hostable Kubernetes-based control plane on top, managed with the waxctl CLI and Helm chart, with deployment targets that include AWS, GCP, and the AWS Marketplace.
finops:
- has_sources: false
  method: generated
  name: Bytewax Finops
  primary_unit: ''
  service_category: API
  slug: bytewax-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bytewax.png
layout: provider
modified: '2026-05-23'
name: Bytewax
nav: Providers
network: true
overview: 'Bytewax is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Stream Processing, Python, Dataflows, Real-Time, and Kafka.


  Bytewax''s developer surface includes developer portal, documentation, pricing, engineering blog, GitHub presence, code examples, and 18 more developer resources.'
plans:
- name: Bytewax Plans Pricing
  plan_count: 1
  slug: bytewax-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Bytewax Rate Limits
  slug: bytewax-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    - against: base
      contribution: 4.12
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 26.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bytewax/bytewax-2026-06-20T173827.png
security:
- kind: domain-security
  name: Bytewax Domain Security
  slug: bytewax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bytewax
tags:
- Stream Processing
- Python
- Dataflows
- Real-Time
- Kafka
- Windowing
- Connectors
- Distributed Systems
- Kubernetes
- Open Source
website: https://bytewax.io
---

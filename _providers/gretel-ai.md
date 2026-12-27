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
  - '{''url'': ''https://gretel.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.nvidia.com/en-us/use-cases/synthetic-data-generation-for-agentic-ai/ — a different registrable domain (gretel.ai -> nvidia.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Gretel's synthetic data platform. Lets you ingest data, manage projects, train models, run record handlers, and pull artifacts. Used as the backend for the gretel-client Python SDK and CL
  name: Gretel REST API
  slug: rest-api
- description: Python SDK and CLI (gretel-client) for interacting with Gretel APIs. Provides a high-level Gretel interface plus lower-level Projects, Models, and Record Handler SDKs.
  name: Gretel Python Client SDK
  slug: python-sdk
artifact_total: 6
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/gretelai/gretel-python-client/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/gretelai/gretel-python-client/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/gretelai/gretel-python-client/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/gretel-ai/security/gretel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gretel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gretel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gretel.ai/
- group: docs
  title: ''
  type: APIDocs
  url: https://api.docs.gretel.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/gretelai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gretelai
- group: commercial
  href: https://artifacts.apis.io/gretel-ai/plans/gretel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gretel-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gretel-ai/rate-limits/gretel-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gretel-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gretel-ai/finops/gretel-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/gretel-ai-finops.yml
created: '2026-05-23'
description: Gretel is a synthetic data platform for tabular, text, and time-series data. It pairs a REST API and Python client (gretel-client) with Gretel Navigator and a library of model recipes for generating, transforming, and de-identifying data. The platform exposes ingestion, project, model, and record-handler endpoints over HTTPS.
finops:
- has_sources: false
  method: generated
  name: Gretel Finops
  primary_unit: ''
  service_category: API
  slug: gretel-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gretel-ai.png
layout: provider
modified: '2026-05-23'
name: Gretel
nav: Providers
network: true
overview: 'Gretel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Synthetic Data, Privacy Engineering, Tabular, Text, and Time Series.


  Gretel''s developer surface includes documentation, GitHub presence, and 10 more developer resources.'
plans:
- name: Gretel Plans Pricing
  plan_count: 1
  slug: gretel-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Gretel Rate Limits
  slug: gretel-ai-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 1.21
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 12.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 25.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gretel-ai/gretel-ai-2026-06-20T182404.png
security:
- kind: domain-security
  name: Gretel Domain Security
  slug: gretel-ai-domain-security
  summary_line: TLSv1.2 · DMARC
slug: gretel-ai
tags:
- Synthetic Data
- Privacy Engineering
- Tabular
- Text
- Time Series
- REST
- Python SDK
- Ai Data
website: https://gretel.ai/
---

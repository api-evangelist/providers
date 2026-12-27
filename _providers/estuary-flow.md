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
    auth_clarity: bearer
    cli: quarter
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: REST/JSON API backing the Estuary Flow web dashboard and flowctl CLI. Manages captures, collections, materializations, derivations, drafts, publications, tenants, and role grants. Authenticated with a
  name: Estuary Flow Agent API
  slug: agent-api
- description: OpenMetrics-compatible endpoint that exposes per-task pipeline metrics for captures, materializations, and derivations. Designed to be scraped by Prometheus or other OpenMetrics-aware observability sy
  name: Estuary Flow OpenMetrics API
  slug: openmetrics-api
- description: 'Command-line tool for authoring, drafting, testing, and publishing Flow catalogs (captures, collections, derivations, materializations). Wraps the Flow agent API and integrates with local development '
  name: flowctl CLI
  slug: flowctl-cli
- description: Open-source library of source and destination connectors for SaaS apps, databases, message queues, warehouses, lakehouses, and file systems. Connectors run inside the Flow runtime and are configured a
  name: Estuary Flow Connectors
  slug: connectors
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/estuary-flow/plans/estuary-flow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/estuary-flow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/estuary-flow/rate-limits/estuary-flow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/estuary-flow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/estuary-flow/finops/estuary-flow-finops.yml
  title: ''
  type: FinOps
  url: finops/estuary-flow-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/estuary/flow/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/estuary/flow/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/estuary/flow/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/estuary-flow/security/estuary-flow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estuary-flow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://estuary.dev
- group: start
  title: ''
  type: Portal
  url: https://docs.estuary.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.estuary.dev
- group: start
  title: ''
  type: Signup
  url: https://dashboard.estuary.dev/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.estuary.dev
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.estuary.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://estuary.dev/pricing/
- group: company
  title: ''
  type: Blog
  url: https://estuary.dev/blog/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/estuary
- group: other
  title: ''
  type: Repository
  url: https://github.com/estuary/flow
- group: build
  title: ''
  type: CLI
  url: https://docs.estuary.dev/concepts/flowctl/
- group: build
  title: ''
  type: Integrations
  url: https://docs.estuary.dev/reference/Connectors/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://estuary.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://estuary.dev/privacy/
- group: operate
  title: ''
  type: Support
  url: https://estuary.dev/contact-us/
- group: operate
  title: ''
  type: Community
  url: https://go.estuary.dev/slack
- group: agent
  title: ''
  type: LlmsText
  url: https://estuary.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/estuary-flow/terms/estuary-flow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/estuary-flow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/estuary-flow/privacy/estuary-flow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/estuary-flow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/estuary-flow/eligibility/estuary-flow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/estuary-flow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/estuary-flow/ai-preferences/estuary-flow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/estuary-flow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/estuary-flow/data-license/estuary-flow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/estuary-flow-data-license.yml
created: '2026-05-23'
description: Estuary Flow is a real-time data movement and transformation platform combining streaming infrastructure, a runtime, and an open-source ecosystem of connectors. It supports change data capture (CDC), SaaS integration, database replication, streaming lakehouse, and real-time analytics pipelines. Users build pipelines as captures, collections, derivations, and materializations - manageable from the web dashboard, the flowctl CLI, and a REST/agent API.
finops:
- has_sources: false
  method: generated
  name: Estuary Flow Finops
  primary_unit: ''
  service_category: API
  slug: estuary-flow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/estuary-flow.png
layout: provider
modified: '2026-05-23'
name: Estuary Flow
nav: Providers
network: true
overview: 'Estuary Flow is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Streaming, Change Data Capture, ETL, and ELT.


  Estuary Flow''s developer surface includes developer portal, documentation, signup flow, pricing, engineering blog, GitHub presence, CLI, and 22 more developer resources.'
plans:
- name: Estuary Flow Plans Pricing
  plan_count: 1
  slug: estuary-flow-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Estuary Flow Rate Limits
  slug: estuary-flow-rate-limits
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 31.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 31.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/estuary-flow/estuary-flow-2026-06-20T180830.png
security:
- kind: domain-security
  name: Estuary Flow Domain Security
  slug: estuary-flow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: estuary-flow
tags:
- Data
- Streaming
- Change Data Capture
- ETL
- ELT
- Real-Time
- Data Pipeline
- Connectors
- Lakehouse
website: https://estuary.dev
---

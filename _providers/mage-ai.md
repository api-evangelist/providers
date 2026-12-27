---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Mage Agentic Access
  operation_count: 15
  slug: mage-ai-agentic-access
  summary_line: 15 operations · 9 acting
api_count: 1
apis:
- baseURL: http://localhost:6789/api
  baseurl_source: declared
  description: Manage data loader, transformer, and data exporter blocks.
  name: Mage Blocks API
  slug: mage-ai-blocks-api
- baseURL: http://localhost:6789/api
  baseurl_source: declared
  description: Trigger pipeline runs and read run status.
  name: Mage Pipeline Runs API
  slug: mage-ai-pipeline-runs-api
- baseURL: http://localhost:6789/api
  baseurl_source: declared
  description: Manage triggers (schedule, event, and API triggers).
  name: Mage Pipeline Schedules API
  slug: mage-ai-pipeline-schedules-api
- baseURL: http://localhost:6789/api
  baseurl_source: declared
  description: Manage pipelines.
  name: Mage Pipelines API
  slug: mage-ai-pipelines-api
artifact_total: 17
collections:
- collection_type: open
  name: Mage Blocks API
  slug: open-mage-ai-blocks-api
- collection_type: open
  name: Mage Blocks Pipeline Runs API
  slug: open-mage-ai-pipeline-runs-api
- collection_type: open
  name: Mage Blocks Pipeline Schedules API
  slug: open-mage-ai-pipeline-schedules-api
- collection_type: open
  name: Mage Blocks Pipelines API
  slug: open-mage-ai-pipelines-api
- collection_type: open
  name: Mage API
  slug: open-mage-ai
common:
- group: agent
  href: https://artifacts.apis.io/mage-ai/agentic-access/mage-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mage-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mage-ai/security/mage-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mage-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mage-ai/security/mage-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mage-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mage-ai/authentication/mage-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mage-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mage-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/magetech
- group: company
  title: ''
  type: Website
  url: https://www.mage.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mage.ai
- group: commercial
  href: https://artifacts.apis.io/mage-ai/plans/mage-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mage-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mage-ai/rate-limits/mage-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mage-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mage-ai/finops/mage-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/mage-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.mage.ai/blog
created: '2026-06-20'
description: Mage is an open-source data pipeline tool for building, running, and managing data pipelines from transformer, data loader, and data exporter blocks. The self-hosted Mage app exposes a REST API for triggering pipeline runs and managing pipelines, blocks, pipeline runs, and schedules; Mage Pro is the managed cloud edition.
finops:
- has_sources: true
  method: generated
  name: Mage Finops
  primary_unit: ''
  service_category: Analytics
  slug: mage-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mage-ai.png
layout: provider
modified: '2026-06-20'
name: Mage
nav: Providers
network: true
overview: 'Mage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Blocks API, Pipeline Runs API, Pipeline Schedules API, and 1 more. Tagged areas include Data Pipeline, Orchestration, ETL, Data Engineering, and Open Source.


  The Mage catalog on APIs.io includes 1 Spectral governance ruleset.


  Mage''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Mage Plans Pricing
  plan_count: 5
  slug: mage-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: Mage Rate Limits
  slug: mage-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Mage API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: mage-ai-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 45.7
    developer_ergonomics: 31.4
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mage-ai/mage-ai-2026-06-20T184836.png
security:
- kind: authentication
  name: Mage Authentication
  slug: mage-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mage Domain Security
  slug: mage-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mage Vulnerability Disclosure
  slug: mage-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mage-ai
tags:
- Data Pipeline
- Orchestration
- ETL
- Data Engineering
- Open Source
website: https://www.mage.ai
---

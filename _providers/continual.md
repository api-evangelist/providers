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
    agent_skills: verified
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://continual.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/continual/plans/continual-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/continual-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://continual.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/continual-ai
- group: build
  href: https://artifacts.apis.io/continual/packages/continual-packages.yml
  title: ''
  type: Packages
  url: packages/continual-packages.yml
- group: build
  href: https://artifacts.apis.io/continual/packages/continual-packages.yml
  title: ''
  type: SDKs
  url: packages/continual-packages.yml
- group: build
  href: https://artifacts.apis.io/continual/cli/continual-cli.yml
  title: ''
  type: CLI
  url: cli/continual-cli.yml
- group: build
  title: ''
  type: SourceCode
  url: https://pypi.org/project/continual/
- group: agent
  href: https://artifacts.apis.io/continual/llms/continual-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/continual-llms.txt
- group: agent
  href: https://artifacts.apis.io/continual/well-known/continual-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/continual-well-known.yml
- group: auth
  href: https://artifacts.apis.io/continual/security/continual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/continual-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/continual-ai/company-os
created: '2026-07-17'
description: 'Continual was an operational-AI / MLOps platform for the modern data stack, founded by Tristan Zajonc (previously Sense, acquired by Cloudera) and Tyler Kohn (co-founder of RichRelevance). It let data and analytics teams declaratively build, deploy, and continuously maintain production predictive models directly inside cloud data warehouses — Snowflake, Databricks, and BigQuery — using SQL and dbt as the primary interface rather than bespoke ML pipelines. The company raised a seed round led by Amplify Partners and a $14.5M Series A in 2022. The product is now dormant: continual.ai is a parked single-page shell, the documentation host redirects to the homepage, and the last release of the first-party Python CLI + SDK on PyPI was in March 2023. This profile captures the verifiable public artifacts that remain — the PyPI package, the GitHub organization, and a live domain-security posture.'
image: https://continual.ai/favicon.svg
layout: provider
modified: '2026-07-18'
name: Continual
nav: Providers
network: true
overview: 'Continual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Machine Learning, MLOps, and Artificial Intelligence.


  Continual''s developer surface includes pricing, CLI, and 10 more developer resources.'
plans:
- name: Continual Plans Pricing
  plan_count: 3
  slug: continual-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.83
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
    developer_ergonomics: 22.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/continual/continual-2026-07-25T210341.png
security:
- kind: domain-security
  name: Continual Domain Security
  slug: continual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: continual
tags:
- Company
- Developer Tools
- Machine Learning
- MLOps
- Artificial Intelligence
- Data
- Modern Data Stack
- Snowflake
- SQL
website: https://continual.ai
---

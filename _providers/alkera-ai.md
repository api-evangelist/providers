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
    cli: quarter
    consent_identity: signal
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/alkera-ai/security/alkera-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alkera-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alkera.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alkera.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alkera.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alkera.ai/quickstart
- group: other
  title: ''
  type: Installation
  url: https://docs.alkera.ai/installation
- group: commercial
  title: ''
  type: Pricing
  url: https://alkera.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.alkera.ai
- group: start
  title: ''
  type: Login
  url: https://app.alkera.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alkera.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alkera.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.alkera.ai/changelog
- group: operate
  href: https://artifacts.apis.io/alkera-ai/changelog/alkera-ai-changelog.yml
  title: Alkera changelog artifact
  type: ChangeLog
  url: changelog/alkera-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/alkera-ai/llms/alkera-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alkera-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/alkera-ai/packages/alkera-ai-packages.yml
  title: ''
  type: Packages
  url: packages/alkera-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/alkera-ai/cli/alkera-ai-cli.yml
  title: ''
  type: CLI
  url: cli/alkera-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/alkera-ai/lifecycle/alkera-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alkera-ai-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/alkera-ai/terms/alkera-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alkera-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alkera-ai/privacy/alkera-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alkera-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alkera-ai/eligibility/alkera-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alkera-ai-eligibility.yml
created: '2026-07-17'
description: Alkera is an AI data-engineering agent that works across your data stack from the command line and inside your editor to build, migrate, optimize, and debug data pipelines. It ships as a CLI and an IDE extension (VS Code and Open VSX forks such as Cursor and Windsurf), and pairs a cross-platform column-level lineage engine with a living knowledge base so the agent understands what your data means and what your team already decided about it. Alkera connects natively to 14+ platforms including Snowflake, Databricks, BigQuery, dbt, and Airflow, builds new pipelines end to end (sources, models, tests, orchestration), migrates legacy systems while verifying functional equivalence, removes dead pipelines, refactors slow models, and performs root-cause analysis with blast-radius awareness. It ranked first on DataAgentBench (83.28% Pass@1). Enterprise deployments add SSO/SAML, SCIM & IAM, audit logs, pooled usage, VPC and on-prem deployment, zero data retention by default, data residency
  controls, and SLAs.
image: https://alkera.ai/og-image.png
layout: provider
modified: '2026-07-17'
name: Alkera Ai
nav: Providers
network: true
overview: 'Alkera Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Engineering, AI Agents, Data Pipeline, and Data Lineage.


  Alkera Ai''s developer surface includes documentation, getting-started guide, pricing, signup flow, changelog, CLI, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 21.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alkera-ai/alkera-ai-2026-07-25T195631.png
security:
- kind: domain-security
  name: Alkera Ai Domain Security
  slug: alkera-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alkera-ai
tags:
- Company
- Data Engineering
- AI Agents
- Data Pipeline
- Data Lineage
- Developer Tools
- CLI
- IDE Extension
- Data Stack
website: https://alkera.ai
---

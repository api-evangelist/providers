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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://meltano.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.meltano.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meltano.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.meltano.com/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meltano
- group: company
  title: ''
  type: Blog
  url: https://meltano.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://meltano.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://meltano.com/slack
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meltano.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meltano.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLogLink
  url: https://github.com/meltano/meltano/releases
- group: build
  href: https://artifacts.apis.io/meltano/packages/meltano-packages.yml
  title: ''
  type: Packages
  url: packages/meltano-packages.yml
- group: build
  href: https://artifacts.apis.io/meltano/packages/meltano-packages.yml
  title: ''
  type: SDKs
  url: packages/meltano-packages.yml
- group: build
  href: https://artifacts.apis.io/meltano/cli/meltano-cli.yml
  title: ''
  type: CLI
  url: cli/meltano-cli.yml
- group: operate
  href: https://artifacts.apis.io/meltano/changelog/meltano-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/meltano-changelog.yml
- group: design
  href: https://artifacts.apis.io/meltano/lifecycle/meltano-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meltano-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/meltano/conformance/meltano-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meltano-conformance.yml
- group: auth
  href: https://artifacts.apis.io/meltano/security/meltano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meltano-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/meltano/llms/meltano-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meltano-llms.txt
- group: commercial
  href: https://artifacts.apis.io/meltano/terms/meltano-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meltano-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meltano/privacy/meltano-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meltano-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meltano/eligibility/meltano-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meltano-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meltano/ai-preferences/meltano-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meltano-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meltano/data-license/meltano-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meltano-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meltano/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meltano/hub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meltano/files-melty-ai
created: '2026-07-17'
description: Meltano is an open-source, declarative, code-first data integration engine (ELT+) built on the open Singer standard. It lets data teams extract, load, transform, and test data across 600+ pre-built connectors sourced from Meltano Hub, managing entire pipelines as version-controlled code through the meltano CLI and a declarative meltano.yml project file. Meltano integrates with dbt for transformation and Elementary for data validation, and offers the Meltano Singer SDK for building custom taps and targets. It originated as a GitLab project and is backed by GV. Meltano exposes no public REST/HTTP API; it is a CLI-first DataOps platform.
image: https://meltano.com/meltano-logo.svg
layout: provider
modified: '2026-07-20'
name: Meltano
nav: Providers
network: true
overview: 'Meltano is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Data Integration, ELT, and Data Pipeline.


  Meltano''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, CLI, changelog, and 20 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 28.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.8
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 59.8
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 28.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meltano/meltano-2026-08-07T172452.png
security:
- kind: domain-security
  name: Meltano Domain Security
  slug: meltano-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meltano
tags:
- Company
- Enterprise
- Data Integration
- ELT
- Data Pipeline
- Data Engineering
- Open Source
- DataOps
- Singer
website: https://meltano.com
---

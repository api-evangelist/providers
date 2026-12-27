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
    agent_skills: partial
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://outerbounds.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.outerbounds.com
- group: start
  title: ''
  type: GettingStarted
  url: https://outerbounds.com/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/outerbounds
- group: company
  title: ''
  type: Blog
  url: https://outerbounds.com/blog
- group: operate
  title: ''
  type: Support
  url: http://slack.outerbounds.co/
- group: start
  title: ''
  type: SignUp
  url: https://outerbounds.com/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outerbounds.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outerbounds.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/outerbounds/packages/outerbounds-packages.yml
  title: ''
  type: Packages
  url: packages/outerbounds-packages.yml
- group: build
  href: https://artifacts.apis.io/outerbounds/packages/outerbounds-packages.yml
  title: ''
  type: SDKs
  url: packages/outerbounds-packages.yml
- group: build
  href: https://artifacts.apis.io/outerbounds/cli/outerbounds-cli.yml
  title: ''
  type: CLI
  url: cli/outerbounds-cli.yml
- group: design
  href: https://artifacts.apis.io/outerbounds/conformance/outerbounds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outerbounds-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://outerbounds.com
- group: auth
  href: https://artifacts.apis.io/outerbounds/security/outerbounds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outerbounds-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/outerbounds/llms/outerbounds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outerbounds-llms.txt
- group: other
  href: https://artifacts.apis.io/outerbounds/compliance/outerbounds-compliance.yml
  title: ''
  type: Attestations
  url: compliance/outerbounds-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/outerbounds/ob-agentic-code-example
created: '2026-07-17'
description: 'Outerbounds is a fully managed platform for building and deploying production-grade AI, ML, and data systems, built on the open-source Metaflow framework originally developed at Netflix. It brings data, models, and agents together with software discipline: scalable, cost-efficient compute integrated with a customer''s existing cloud and data platforms, GPU access and autoscaling, consistent offline/online runtimes, and enterprise controls including SOC 2 and HIPAA. The developer surface is the Metaflow Python SDK and the outerbounds configuration CLI rather than a public REST API. Outerbounds is joining Anaconda.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/outerbounds.png
layout: provider
modified: '2026-07-20'
name: Outerbounds
nav: Providers
network: true
overview: 'Outerbounds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Analytics, Machine Learning, MLOps, and Artificial Intelligence.


  Outerbounds'' developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, CLI, and 12 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 26.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 26.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/outerbounds/outerbounds-2026-08-07T191054.png
security:
- kind: domain-security
  name: Outerbounds Domain Security
  slug: outerbounds-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: outerbounds
tags:
- Company
- Data Analytics
- Machine Learning
- MLOps
- Artificial Intelligence
- Data Science
- Metaflow
- Compute
- Python
website: https://outerbounds.com
---

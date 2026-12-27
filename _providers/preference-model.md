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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Karotte is Preference Model's open-source (MIT) framework for building robust RL environments. Tasks are written in Python; Karotte builds them into a sandbox (Apple container, Firecracker, Docker, Po
  name: Karotte
  slug: karotte
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/preference-model/cli/preference-model-cli.yml
  title: ''
  type: CLI
  url: cli/preference-model-cli.yml
- group: other
  href: https://artifacts.apis.io/preference-model/hosts/preference-model-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/preference-model-hosts.yml
- group: build
  href: https://artifacts.apis.io/preference-model/integrations/preference-model-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/preference-model-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/preference-model/vendors/preference-model-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/preference-model-vendors.yml
- group: build
  href: https://artifacts.apis.io/preference-model/packages/preference-model-packages.yml
  title: ''
  type: SDKs
  url: packages/preference-model-packages.yml
- group: build
  href: https://artifacts.apis.io/preference-model/packages/preference-model-packages.yml
  title: ''
  type: Packages
  url: packages/preference-model-packages.yml
- group: auth
  href: https://artifacts.apis.io/preference-model/security/preference-model-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preference-model-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.preferencemodel.com/
- group: company
  title: ''
  type: Blog
  url: https://www.preferencemodel.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/preferencemodel
- group: docs
  title: ''
  type: Documentation
  url: https://karotte.dev/
- group: company
  title: ''
  type: Careers
  url: https://www.preferencemodel.com/careers/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/preferencemodel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/preferencemodel/about/
created: '2026-12-23'
description: Preference Model is a San Francisco superintelligence data research company that builds, verifies and researches reinforcement-learning (RL) environments for training capable, better-aligned frontier models, treating graders and harnesses as an attack surface hardened against reward hacking. It publishes alignment benchmarks and model safety assessments, and maintains Karotte, an open-source Python framework and CLI for building robust RL environments in which agents work inside sandboxed VMs, are scored, and have every step recorded in a transcript. It offers no public hosted API; its developer surface is the Karotte package, CLI and documentation.
image: https://www.preferencemodel.com/og-image.png
layout: provider
modified: '2026-12-23'
name: Preference Model
nav: Providers
network: true
overview: 'Preference Model is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Reinforcement Learning, AI Safety, and Benchmarks.


  Preference Model''s developer surface includes CLI, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Preference Model Plans Pricing
  plan_count: 0
  slug: preference-model-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Preference Model Rate Limits
  slug: preference-model-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 14.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Preference Model Domain Security
  slug: preference-model-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: preference-model
tags:
- Company
- Artificial Intelligence
- Reinforcement Learning
- AI Safety
- Benchmarks
- Open Source
- Machine Learning
website: https://www.preferencemodel.com/
---

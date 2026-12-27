---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: false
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/elementl/plans/elementl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elementl-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://dagster.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://dagster.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dagster.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dagster.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dagster.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dagster.io/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://dagster.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dagster.plus/signup
- group: start
  title: ''
  type: Login
  url: https://dagster.plus
- group: company
  title: ''
  type: Blog
  url: https://dagster.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dagster-io
- group: operate
  title: ''
  type: Support
  url: https://dagster.io/support
- group: operate
  title: ''
  type: Community
  url: https://dagster.io/community
- group: operate
  title: ''
  type: StatusPage
  url: https://dagstercloud.statuspage.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dagster.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dagster.io/privacy
- group: auth
  href: https://artifacts.apis.io/elementl/security/elementl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elementl-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dagster.io/security
- group: auth
  href: https://artifacts.apis.io/elementl/security/elementl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elementl-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://dagster.io/security
- group: auth
  href: https://artifacts.apis.io/elementl/security/elementl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elementl-domain-security.yml
- group: other
  href: https://artifacts.apis.io/elementl/privacy/elementl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elementl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elementl/compliance/elementl-compliance.yml
  title: ''
  type: Attestations
  url: compliance/elementl-compliance.yml
created: '2026-07-17'
description: Elementl, Inc. is the company behind Dagster, rebranded as Dagster Labs in August 2023. Founded in 2018 by Nick Schrock (creator of GraphQL) and led by CEO Pete Hunt, the San Francisco company builds Dagster, an open-source, Apache-2.0 licensed, cloud-native data orchestration platform, and Dagster+, its managed cloud offering. Dagster's defining innovation is the Software-Defined Asset model, which treats data tables, ML models, and datasets as first-class, versioned objects with built-in lineage, data quality checks, and observability rather than as ordered task lists. The platform exposes a GraphQL API and a REST API for reporting external asset materializations, checks, and observations, plus Python and CLI clients. The company has raised roughly $48.8M, including a $33M Series B (2023) led by Georgian with participation from Sequoia, Index Ventures, Amplify, 8VC, Human Capital, Hanover, and Slow. The Dagster product API surface is catalogued separately in the api-evangelist/dagster
  profile.
image: https://cdn.prod.website-files.com/681399f654933b29e12fb8bd/681cb5f07ccf87ece14559ef_OG%20-%20v2FIX.jpg
layout: provider
modified: '2026-10-06'
name: Elementl
nav: Providers
network: true
overview: 'Elementl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Data Orchestration, Data Engineering, and Data Pipeline.


  Elementl''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, support, and 17 more developer resources.'
plans:
- name: Elementl Plans Pricing
  plan_count: 3
  slug: elementl-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 36.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elementl/elementl-2026-07-25T213125.png
security:
- kind: domain-security
  name: Elementl Domain Security
  slug: elementl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Elementl Vulnerability Disclosure
  slug: elementl-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Elementl Trust Center
  slug: elementl-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: elementl
tags:
- Company
- Open Source
- Data Orchestration
- Data Engineering
- Data Pipeline
- DataOps
- Observability
- Analytics
- Machine Learning
- Cloud
- Workflow Automation
- Python
website: https://dagster.io
---

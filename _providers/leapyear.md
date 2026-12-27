---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The first-party Python client library for LeapYear Core. The Client class opens an authenticated connection to a self-hosted LeapYear server and exposes administrative resources (databases, tables, co
  name: LeapYear Python Client
  slug: leapyear-python-client
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://leapyear-python-docs.readthedocs-hosted.com
- group: docs
  title: ''
  type: Documentation
  url: https://leapyear-python-docs.readthedocs-hosted.com/en/4.1.1/
- group: docs
  title: ''
  type: APIReference
  url: https://leapyear-python-docs.readthedocs-hosted.com/en/4.1.1/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://leapyear-python-docs.readthedocs-hosted.com/en/4.1.1/tutorial.html
- group: auth
  href: https://artifacts.apis.io/leapyear/authentication/leapyear-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leapyear-authentication.yml
- group: build
  href: https://artifacts.apis.io/leapyear/packages/leapyear-packages.yml
  title: ''
  type: Packages
  url: packages/leapyear-packages.yml
- group: build
  href: https://artifacts.apis.io/leapyear/packages/leapyear-packages.yml
  title: ''
  type: SDKs
  url: packages/leapyear-packages.yml
- group: design
  href: https://artifacts.apis.io/leapyear/errors/leapyear-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/leapyear-error-codes.yml
- group: design
  href: https://artifacts.apis.io/leapyear/conventions/leapyear-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leapyear-conventions.yml
- group: design
  href: https://artifacts.apis.io/leapyear/lifecycle/leapyear-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leapyear-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leapyear/data-model/leapyear-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leapyear-data-model.yml
- group: design
  href: https://artifacts.apis.io/leapyear/conformance/leapyear-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leapyear-conformance.yml
- group: auth
  href: https://artifacts.apis.io/leapyear/security/leapyear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leapyear-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/leapyear/llms/leapyear-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leapyear-llms.txt
created: '2026-07-17'
description: 'LeapYear Technologies built an enterprise platform for differentially private analytics and machine learning, letting organizations run statistics, SQL-style queries, feature engineering, and supervised and unsupervised model training against their most sensitive data while a mathematically provable privacy guarantee bounds what any single record can leak. The product shipped as a self-hosted server, LeapYear Core, driven by a first-party Python client library that exposes databases, tables, views, users, groups, permissions, privacy profiles, and per-database privacy budgets as programmable resources. Snowflake announced its intent to acquire LeapYear in February 2023 and closed the acquisition for $62.0 million in cash, folding the differential privacy technology and team into the Snowflake Data Cloud clean-room capabilities. The standalone company surface is now retired: leapyear.io no longer answers on HTTPS. The surviving public developer surface is the hosted LeapYear
  Python client reference for version 4.1.1.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leapyear.png
layout: provider
modified: '2026-09-16'
name: LeapYear
nav: Providers
network: true
overview: 'LeapYear is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Differential Privacy, Machine Learning, and Analytics.


  LeapYear''s developer surface includes documentation, API reference, getting-started guide, authentication, and 10 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leapyear/leapyear-2026-07-25T224754.png
security:
- kind: authentication
  name: LeapYear Authentication
  slug: leapyear-authentication
  summary_line: password/public-key · 3 schemes
- kind: domain-security
  name: LeapYear Domain Security
  slug: leapyear-domain-security
  summary_line: TLSv1.3
slug: leapyear
tags:
- Company
- Privacy
- Differential Privacy
- Machine Learning
- Analytics
- Data Clean Rooms
- Privacy Enhancing Technologies
- Python
- Acquired
website: https://leapyear-python-docs.readthedocs-hosted.com
---

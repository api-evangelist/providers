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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.e6data.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.e6data.com/product-documentation
- group: docs
  title: ''
  type: Documentation
  url: https://docs.e6data.com/product-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.e6data.com/product-documentation/connectors-and-drivers/jdbc-driver/api-support
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.e6data.com/product-documentation/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.e6data.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.e6data.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://docs.e6data.com/product-documentation/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.e6data.com/product-documentation/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.e6data.com/product-documentation/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.e6data.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/e6x-labs
- group: agent
  href: https://artifacts.apis.io/e6data/llms/e6data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/e6data-llms.txt
- group: build
  href: https://artifacts.apis.io/e6data/packages/e6data-packages.yml
  title: ''
  type: Packages
  url: packages/e6data-packages.yml
- group: build
  href: https://artifacts.apis.io/e6data/packages/e6data-packages.yml
  title: ''
  type: SDKs
  url: packages/e6data-packages.yml
- group: auth
  href: https://artifacts.apis.io/e6data/authentication/e6data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/e6data-authentication.yml
- group: design
  href: https://artifacts.apis.io/e6data/conventions/e6data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/e6data-conventions.yml
- group: design
  href: https://artifacts.apis.io/e6data/errors/e6data-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/e6data-error-codes.yml
- group: design
  href: https://artifacts.apis.io/e6data/lifecycle/e6data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/e6data-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/e6data/changelog/e6data-changelog.yml
  title: Release Notes & Updates
  type: ChangeLog
  url: changelog/e6data-changelog.yml
- group: design
  href: https://artifacts.apis.io/e6data/conformance/e6data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/e6data-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.e6data.com/
- group: auth
  href: https://artifacts.apis.io/e6data/security/e6data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/e6data-domain-security.yml
- group: other
  href: https://artifacts.apis.io/e6data/compliance/e6data-compliance.yml
  title: ''
  type: Attestations
  url: compliance/e6data-compliance.yml
created: '2026-07-17'
description: e6data is a lakehouse compute engine built to run high-concurrency, complex SQL analytics and AI workloads directly on open table formats (Apache Iceberg, Delta Lake, Apache Hudi, Hive) with zero data movement, claiming 10x faster queries at 60% lower cost through a decentralized, Kubernetes-native "atomic" architecture that scales compute incrementally. It deploys serverless or in a customer VPC across AWS, GCP and Azure, and interoperates with Databricks, Snowflake, Redshift and Microsoft Fabric. Developers connect over SQL via a JDBC type-4 driver, an official Python connector, and common BI/SQL tools (DBeaver, Superset, Tableau, Power BI, Metabase, Zeppelin, Jupyter), plus a narrow REST surface for query-history reporting. Access is authenticated with Personal Access Tokens and Service Accounts and governed by RBAC with row/column-level controls and SSO. Backed by Accel.
image: https://cdn.prod.website-files.com/6772770a5e5d008a7b3c6a6d/6821f8656a89dc1efd5b7bf4_Open%20Graph%20Image.png
layout: provider
modified: '2026-07-18'
name: e6data
nav: Providers
network: true
overview: 'e6data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Data, Analytics, and Lakehouse.


  e6data''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 17 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 19.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/e6data/e6data-2026-07-25T212626.png
security:
- kind: authentication
  name: e6data Authentication
  slug: e6data-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: e6data Domain Security
  slug: e6data-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: e6data
tags:
- Company
- B2B
- Data
- Analytics
- Lakehouse
- SQL
- Query Engine
- Data Infrastructure
- Big Data
website: https://www.e6data.com/
---

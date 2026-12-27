---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Sarus Gateway is the server component of the Sarus privacy layer. It is deployed inside the customer's own environment (Docker or Kubernetes, on-premises or in AWS/Azure/GCP) and is reached by the
  name: Sarus Gateway API
  slug: sarus-gateway
- description: Qrlew is Sarus's open-source (Apache 2.0) SQL manipulation and differential-privacy engine, written in Rust and published under github.com/Qrlew. The Qrlew server wraps it in a small RESTful API — POS
  name: Qrlew Server API
  slug: qrlew-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/sarus/plans/sarus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sarus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sarus/rate-limits/sarus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sarus-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sarus/security/sarus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sarus-domain-security.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Qrlew/server/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.sarus.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sarus.tech/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sarus-tech
- group: company
  title: ''
  type: Blog
  url: https://www.sarus.tech/blog
- group: operate
  title: ''
  type: Support
  url: https://www.sarus.tech/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sarus.tech/privacy-policy
- group: build
  href: https://artifacts.apis.io/sarus/packages/sarus-packages.yml
  title: ''
  type: Packages
  url: packages/sarus-packages.yml
- group: build
  href: https://artifacts.apis.io/sarus/packages/sarus-packages.yml
  title: ''
  type: SDKs
  url: packages/sarus-packages.yml
- group: other
  href: https://artifacts.apis.io/sarus/grpc/sarus-schema.proto
  title: ''
  type: Protobuf
  url: grpc/sarus-schema.proto
- group: build
  href: https://artifacts.apis.io/sarus/examples/qrlew-server-example.http
  title: ''
  type: Examples
  url: examples/qrlew-server-example.http
- group: agent
  href: https://artifacts.apis.io/sarus/llms/sarus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sarus-llms.txt
- group: design
  href: https://artifacts.apis.io/sarus/conformance/sarus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sarus-conformance.yml
- group: design
  href: https://artifacts.apis.io/sarus/lifecycle/sarus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sarus-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sarus/authentication/sarus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sarus-authentication.yml
- group: design
  href: https://artifacts.apis.io/sarus/conventions/sarus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sarus-conventions.yml
- group: operate
  href: https://artifacts.apis.io/sarus/changelog/sarus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sarus-changelog.yml
- group: other
  href: https://artifacts.apis.io/sarus/privacy/sarus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sarus-privacy-policy.yml
created: '2026-08-17'
description: Sarus Technologies is a Paris-based privacy-engineering company (Y Combinator W22, founded 2020 by the team behind AlephD) that builds a privacy layer sitting between sensitive data and the analysts, data scientists and LLMs that need it. The Sarus platform deploys inside the customer's own infrastructure — Docker or Kubernetes, on-premises or on AWS, Azure and GCP — and applies differential privacy, DP-trained synthetic data and on-the-fly SQL and Python query rewriting so practitioners can run analytics, machine learning and LLM fine-tuning on data they never see. Developers reach the platform through the first-party 'sarus' Python client for the Sarus Gateway, a BI connector, and Qrlew, Sarus's open-source Rust SQL-rewriting engine. Because the product is customer-deployed, Sarus publishes no hosted, multi-tenant API base URL and no OpenAPI; its public machine-readable surface is the Sarus Data Spec protobuf schema and the Qrlew server's published request examples.
image: https://cdn.prod.website-files.com/61bc58893bfe8290fd9fa12a/61bc58893bfe827a089fa131_logotype-dark.svg
layout: provider
modified: '2026-09-16'
name: Sarus
nav: Providers
network: true
overview: 'Sarus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Data, Privacy, Differential Privacy, and Synthetic Data.


  Sarus'' developer surface includes documentation, engineering blog, support, code examples, authentication, changelog, and 15 more developer resources.'
plans:
- name: Sarus Plans Pricing
  plan_count: 0
  slug: sarus-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Sarus Rate Limits
  slug: sarus-rate-limits
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 28.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 36.3
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 28.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sarus/sarus-2026-09-02T154419.png
security:
- kind: authentication
  name: Sarus Authentication
  slug: sarus-authentication
  summary_line: session-cookie/openIdConnect · 3 schemes
- kind: domain-security
  name: Sarus Domain Security
  slug: sarus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sarus
tags:
- Company
- Ai Data
- Privacy
- Differential Privacy
- Synthetic Data
- Analytics
- Machine Learning
- Data Governance
- SQL
- Open Source
website: https://www.sarus.tech/
---

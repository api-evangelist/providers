---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
- description: The Granica REST API (v1) lets you programmatically manage all aspects of the Granica platform, including table onboarding, compaction scheduling, catalog connections, query optimization (Optimus), va
  name: Granica APIs V1
  slug: granica-apis-v1
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/granica/security/granica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/granica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.granica.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.granica.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.granica.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.granica.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.granica.ai/getting-started/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.granica.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/granica-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.granica.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.granica.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/granica/llms/granica-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/granica-llms.txt
- group: build
  href: https://artifacts.apis.io/granica/packages/granica-packages.yml
  title: ''
  type: Packages
  url: packages/granica-packages.yml
- group: build
  href: https://artifacts.apis.io/granica/packages/granica-packages.yml
  title: ''
  type: SDKs
  url: packages/granica-packages.yml
- group: auth
  href: https://artifacts.apis.io/granica/authentication/granica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/granica-authentication.yml
- group: auth
  href: https://artifacts.apis.io/granica/scopes/granica-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/granica-scopes.yml
- group: design
  href: https://artifacts.apis.io/granica/conventions/granica-conventions.yml
  title: ''
  type: Conventions
  url: conventions/granica-conventions.yml
- group: design
  href: https://artifacts.apis.io/granica/errors/granica-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/granica-problem-types.yml
- group: design
  href: https://artifacts.apis.io/granica/data-model/granica-data-model.yml
  title: ''
  type: DataModel
  url: data-model/granica-data-model.yml
- group: design
  href: https://artifacts.apis.io/granica/lifecycle/granica-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/granica-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/granica/conformance/granica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/granica-conformance.yml
- group: auth
  href: https://artifacts.apis.io/granica/security/granica-trust-center.yml
  title: ''
  type: Compliance
  url: security/granica-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/granica/security/granica-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/granica-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/granica/plans/granica-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/granica-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/granica/rate-limits/granica-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/granica-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/granica/terms/granica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/granica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/granica/privacy/granica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/granica-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/granica/compliance/granica-compliance.yml
  title: ''
  type: Attestations
  url: compliance/granica-compliance.yml
created: '2026-08-22'
description: Granica Computing, Inc. builds an efficiency and data-readiness layer for enterprise AI. Its flagship product, Granica Crunch, is a continuous, policy-driven data lakehouse optimization platform that handles compaction, compression, sorting, clustering, deduplication, vacuuming, partition lifecycle management and query acceleration for Delta Lake, Apache Iceberg and Hive tables sitting in Amazon S3, Google Cloud Storage and Azure. The platform is delivered as a customer-deployed control plane plus data plane (Granica Hosted, On-Premises and Hybrid deployment models on EKS or GKE inside the customer cloud account), so table data never has to leave the customer environment. Granica publishes a public REST API reference — the Granica APIs V1 surface at base path /api/v1 — covering tables, schedules, onboarding, crunch, vacuum, partition expiration, pending deletions, catalog connections, feature flags, Optimus query optimization and object maintenance, authenticated with long-lived
  bearer API keys carrying explicit read/write scopes. The company was formerly known as Project N (the Bolt product line), and still maintains the legacy Bolt SDKs under the project-n-oss GitHub organization.
image: https://www.granica.ai/favicon-granica.svg
layout: provider
modified: '2026-08-22'
name: Granica
nav: Providers
network: true
overview: 'Granica is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Storage, Analytics, and Artificial Intelligence.


  Granica''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, and 22 more developer resources.'
plans:
- name: Granica Plans Pricing
  plan_count: 0
  slug: granica-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Granica Rate Limits
  slug: granica-rate-limits
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    base: 30.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.71
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/granica/granica-2026-09-02T145631.png
security:
- kind: authentication
  name: Granica Authentication
  slug: granica-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Granica Domain Security
  slug: granica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Granica Trust Center
  slug: granica-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, ISO/IEC 27001
slug: granica
tags:
- Company
- Data
- Storage
- Analytics
- Artificial Intelligence
- Machine Learning
- Data Lakehouse
- Cloud Cost Optimization
- Compression
- Data Infrastructure
website: https://www.granica.ai/
---

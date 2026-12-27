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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API (OpenAPI 3.0.1, "Governor External API" v1.0.0) for the self-hosted Synthesized Governor. Trigger TDK masking/generation workflows, list workers, and check health. Authenticated with an X-Acc
  name: Governor External API
  slug: governor-external-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.synthesized.io/post/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.synthesized.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.synthesized.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.synthesized.io/tdk/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.synthesized.io/tdk/latest/user_guide/090_cicd/external_api_reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.synthesized.io/tdk/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synthesized-io
- group: company
  title: ''
  type: Blog
  url: https://www.synthesized.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.synthesized.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synthesized.io/synthesized-software-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synthesized.io/privacy-policy
- group: build
  href: https://artifacts.apis.io/synthesized/packages/synthesized-packages.yml
  title: ''
  type: Packages
  url: packages/synthesized-packages.yml
- group: build
  href: https://artifacts.apis.io/synthesized/packages/synthesized-packages.yml
  title: ''
  type: SDKs
  url: packages/synthesized-packages.yml
- group: agent
  href: https://artifacts.apis.io/synthesized/llms/synthesized-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synthesized-llms.txt
- group: auth
  href: https://artifacts.apis.io/synthesized/authentication/synthesized-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synthesized-authentication.yml
- group: operate
  href: https://artifacts.apis.io/synthesized/changelog/synthesized-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/synthesized-changelog.yml
- group: design
  href: https://artifacts.apis.io/synthesized/lifecycle/synthesized-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synthesized-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/synthesized/lifecycle/synthesized-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/synthesized-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/synthesized/conventions/synthesized-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synthesized-conventions.yml
- group: design
  href: https://artifacts.apis.io/synthesized/conformance/synthesized-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synthesized-conformance.yml
- group: build
  href: https://artifacts.apis.io/synthesized/cli/synthesized-cli.yml
  title: ''
  type: CLI
  url: cli/synthesized-cli.yml
- group: agent
  href: https://artifacts.apis.io/synthesized/mcp/synthesized-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/synthesized-mcp.yml
- group: auth
  href: https://artifacts.apis.io/synthesized/security/synthesized-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthesized-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/synthesized/terms/synthesized-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synthesized-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synthesized/privacy/synthesized-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synthesized-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synthesized/eligibility/synthesized-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synthesized-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/synthesized/data-license/synthesized-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/synthesized-data-license.yml
created: '2026-07-17'
description: Synthesized is an AI-native test data management (TDM) platform that automates the provisioning of production-realistic, privacy-preserving data for software testing, database migrations, CI/CD pipelines, and AI/ML validation. Its Test Data Kit (TDK) masks, subsets, and generates data across databases including PostgreSQL, MySQL, Oracle, SQL Server, SAP HANA and Db2, and enterprise applications like SAP, Oracle Fusion, Workday, Microsoft D365, ServiceNow and Salesforce. The Governor External API and first-party Python SDK (published to PyPI) let teams trigger masking and generation workflows programmatically and embed compliant synthetic data into their pipelines, with policy-driven masking aligned to GDPR, CCPA and CPRA.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synthesized.png
layout: provider
modified: '2026-10-06'
name: Synthesized
nav: Providers
network: true
overview: 'Synthesized is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Test Data, Synthetic Data, Data Masking, and Privacy.


  Synthesized''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, changelog, and 20 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 31.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synthesized/synthesized-2026-09-02T161633.png
security:
- kind: authentication
  name: Synthesized Authentication
  slug: synthesized-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Synthesized Domain Security
  slug: synthesized-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synthesized
tags:
- Company
- Test Data
- Synthetic Data
- Data Masking
- Privacy
- Test Data Management
- Compliance
- Machine Learning
- Database
- Developer Tools
website: https://www.synthesized.io
---

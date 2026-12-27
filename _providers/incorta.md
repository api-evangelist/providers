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
    error_semantics: derived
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tenant-scoped REST API for loading schemas, querying business views, extracting data to external tables, scheduling dashboard reports, and administration. Authenticated with a bearer Personal Access T
  name: Incorta Public API v2
  slug: incorta-public-api-v2
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.incorta.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.incorta.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.incorta.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.incorta.com/latest/references-public-api-v2/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.incorta.com/latest/references-public-api-v2/
- group: operate
  title: ''
  type: Support
  url: https://community.incorta.com/
- group: company
  title: ''
  type: Blog
  url: https://www.incorta.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Incorta
- group: operate
  title: ''
  type: StatusPage
  url: https://status.incorta.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.incorta.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.incorta.com/privacy
- group: auth
  href: https://artifacts.apis.io/incorta/security/incorta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/incorta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/incorta/authentication/incorta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/incorta-authentication.yml
- group: design
  href: https://artifacts.apis.io/incorta/conventions/incorta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/incorta-conventions.yml
- group: design
  href: https://artifacts.apis.io/incorta/errors/incorta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/incorta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/incorta/lifecycle/incorta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/incorta-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/incorta/lifecycle/incorta-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/incorta-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/incorta/changelog/incorta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/incorta-changelog.yml
- group: design
  href: https://artifacts.apis.io/incorta/conformance/incorta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incorta-conformance.yml
- group: build
  href: https://artifacts.apis.io/incorta/packages/incorta-packages.yml
  title: ''
  type: Packages
  url: packages/incorta-packages.yml
- group: build
  href: https://artifacts.apis.io/incorta/packages/incorta-packages.yml
  title: ''
  type: SDKs
  url: packages/incorta-packages.yml
- group: build
  href: https://artifacts.apis.io/incorta/cli/incorta-cli.yml
  title: ''
  type: CLI
  url: cli/incorta-cli.yml
- group: design
  href: https://artifacts.apis.io/incorta/components/incorta-components.yml
  title: ''
  type: Components
  url: components/incorta-components.yml
- group: agent
  href: https://artifacts.apis.io/incorta/mcp/incorta-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/incorta-mcp.yml
- group: agent
  href: https://artifacts.apis.io/incorta/llms/incorta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incorta-llms.txt
- group: auth
  href: https://artifacts.apis.io/incorta/security/incorta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incorta-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/incorta/terms/incorta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/incorta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/incorta/privacy/incorta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/incorta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/incorta/eligibility/incorta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/incorta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/incorta/data-license/incorta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/incorta-data-license.yml
created: '2026-07-17'
description: Incorta is a unified data and analytics platform that lets teams acquire, enrich, analyze, and act on operational data without a traditional data warehouse or heavy dimensional modeling, using its Direct Data Mapping engine to query source data directly at high speed. For developers, Incorta exposes a tenant-scoped Public API (v1 and v2) under /incorta/api/v2 for loading physical schemas, querying business views, extracting data to external tables, scheduling dashboard reports, and administration, authenticated with Personal Access Tokens or OAuth 2.0 JWTs. Incorta also ships a Python CLI for metadata import/export, Python Data APIs for external notebooks, and a TypeScript Component SDK for building custom dashboard visualizations. Incorta is backed by GV and Kleiner Perkins.
image: https://cdn.prod.website-files.com/67b7abfbb037e687d0a415ec/67ec5981d1278178491febdf_Incorta-OG.jpg
layout: provider
modified: '2026-07-19'
name: Incorta
nav: Providers
network: true
overview: 'Incorta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Analytics, Business Intelligence, and Data Platform.


  Incorta''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 23 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 34.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 36.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incorta/incorta-2026-07-25T222238.png
security:
- kind: authentication
  name: Incorta Authentication
  slug: incorta-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Incorta Domain Security
  slug: incorta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Incorta Trust Center
  slug: incorta-trust-center
  summary_line: trust center published
slug: incorta
tags:
- Company
- Enterprise
- Analytics
- Business Intelligence
- Data Platform
- Data Analytics
- Data Integration
- Dashboards
website: https://www.incorta.com
---

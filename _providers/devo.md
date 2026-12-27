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
    markdown_negotiation: true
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
api_count: 6
apis:
- description: Run queries against data ingested into Devo. Supports synchronous JSON/CSV/TSV responses and asynchronous job-based delivery to repositories (HDFS, Amazon S3, Kafka). Job requests start, stop, check s
  name: Devo Query API
  slug: devo-query-api
- description: Create, read, update, delete, and manage Devo alert definitions and alert instances programmatically.
  name: Devo Alerts API
  slug: devo-alerts-api
- description: Programmatic management of Devo Activeboards (dashboards) — list, retrieve, and administer board definitions.
  name: Devo Activeboards API
  slug: devo-activeboards-api
- description: Manage lookup tables used to enrich queries and correlate data within the Devo platform.
  name: Devo Lookups API
  slug: devo-lookups-api
- description: Administrative provisioning of Devo domains, users, and platform resources.
  name: Devo Provisioning API
  slug: devo-provisioning-api
- description: Manage Devo Relay configuration for secure data forwarding into the platform.
  name: Devo Relay API
  slug: devo-relay-api
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.devo.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.devo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.devo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.devo.com/space/latest/95128251/API+reference
- group: docs
  title: ''
  type: APIReference
  url: https://docs.devo.com/space/latest/95128251/API+reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.devo.com/space/latest/95128301/Running+queries+with+the+Query+API
- group: auth
  href: https://artifacts.apis.io/devo/authentication/devo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DevoInc
- group: company
  title: ''
  type: Blog
  url: https://www.devo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.devo.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.devo.com/demo/
- group: start
  title: ''
  type: Login
  url: https://www.devo.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.devo.com/legal-hub/devo-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.devo.com/privacy/
- group: auth
  href: https://artifacts.apis.io/devo/security/devo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/devo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.devo.com/trust-center/
- group: build
  href: https://artifacts.apis.io/devo/packages/devo-packages.yml
  title: ''
  type: Packages
  url: packages/devo-packages.yml
- group: build
  href: https://artifacts.apis.io/devo/packages/devo-packages.yml
  title: ''
  type: SDKs
  url: packages/devo-packages.yml
- group: build
  href: https://artifacts.apis.io/devo/cli/devo-cli.yml
  title: ''
  type: CLI
  url: cli/devo-cli.yml
- group: design
  href: https://artifacts.apis.io/devo/components/devo-components.yml
  title: ''
  type: Components
  url: components/devo-components.yml
- group: agent
  href: https://artifacts.apis.io/devo/well-known/devo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devo-well-known.yml
- group: design
  href: https://artifacts.apis.io/devo/conventions/devo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devo-conventions.yml
- group: design
  href: https://artifacts.apis.io/devo/conformance/devo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devo-conformance.yml
- group: design
  href: https://artifacts.apis.io/devo/lifecycle/devo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devo-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/devo/security/devo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/devo/llms/devo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/devo/terms/devo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/devo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/devo/privacy/devo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/devo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/devo/eligibility/devo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/devo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/devo/ai-preferences/devo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/devo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/devo/data-license/devo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/devo-data-license.yml
created: '2026-07-17'
description: 'Devo is a cloud-native security data platform delivering unified SIEM, security analytics, and threat detection at petabyte scale, powered by its HyperStream data engine for real-time ingestion and analytics. Devo exposes a public REST API surface for programmatic access to the platform: a Query API for running synchronous and asynchronous (job) queries against ingested data, an Alerts API for managing alert definitions and alert instances, plus Activeboards, Lookups, Provisioning, and Relay APIs. Authentication uses domain API key and secret credentials (HMAC-SHA256 request signing via x-logtrust-apikey / -timestamp / -sign headers) or standalone Bearer tokens. First-party SDKs are published for Python, Node.js, and the browser, alongside a Grafana datasource, a Fluentd plugin, an ML Model Manager client, and a JavaScript application-builder framework. Regional API endpoints are provided for the US (apiv2-us.devo.com) and EU (apiv2-eu.devo.com).'
image: https://www.devo.com/wp-content/themes/devo/assets/images/devo-logo.svg
layout: provider
modified: '2026-10-06'
name: Devo
nav: Providers
network: true
overview: 'Devo is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, SIEM, Security, and Security Data Platform.


  Devo''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, signup flow, and 24 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 35.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 37.1
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/devo/devo-2026-07-25T211822.png
security:
- kind: authentication
  name: Devo Authentication
  slug: devo-authentication
  summary_line: apiKey-hmac/http-bearer · 2 schemes
- kind: domain-security
  name: Devo Domain Security
  slug: devo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Devo Trust Center
  slug: devo-trust-center
  summary_line: SOC 2 Type II
slug: devo
tags:
- Company
- Cybersecurity
- SIEM
- Security
- Security Data Platform
- Threat Detection
- Log Management
- Analytics
- Observability
- Query API
website: https://www.devo.com/
---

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
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://hashboard.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hashboard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hashboard.com/
- group: docs
  title: Developer Reference (Data Ops)
  type: APIReference
  url: https://docs.hashboard.com/docs/data-ops
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hashboard.com/docs/data-ops/quickstart
- group: build
  href: https://artifacts.apis.io/hashboard/cli/hashboard-cli.yml
  title: ''
  type: CLI
  url: cli/hashboard-cli.yml
- group: build
  href: https://artifacts.apis.io/hashboard/packages/hashboard-packages.yml
  title: ''
  type: Packages
  url: packages/hashboard-packages.yml
- group: build
  href: https://artifacts.apis.io/hashboard/packages/hashboard-packages.yml
  title: ''
  type: SDKs
  url: packages/hashboard-packages.yml
- group: auth
  href: https://artifacts.apis.io/hashboard/authentication/hashboard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hashboard-authentication.yml
- group: design
  href: https://artifacts.apis.io/hashboard/conformance/hashboard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hashboard-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.hashboard.com/docs/getting-started/security
- group: design
  href: https://artifacts.apis.io/hashboard/lifecycle/hashboard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hashboard-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hashboard.com/
- group: auth
  href: https://artifacts.apis.io/hashboard/security/hashboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hashboard-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hashboard/llms/hashboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hashboard-llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://hashboard.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://hashboard.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashboard-hq
- group: operate
  title: ''
  type: Support
  url: mailto:support@hashboard.com
- group: commercial
  title: ''
  type: Pricing
  url: https://hashboard.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hashboard.com/getAccess
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hashboard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hashboard.com/terms
created: '2026-07-17'
description: 'Hashboard is a business intelligence (BI) platform built around a BI-as-code workflow: data teams define their semantic layer, metrics, explorations, and dashboards as version-controlled configuration files and manage them with the Hashboard CLI (hb) and the hashquery Python framework. Changes are previewed, code-reviewed, and deployed through CI/CD pipelines (GitHub Actions, dbt Cloud), while the hosted app provides interactive dashboards, metric pages, and self-serve data exploration on top of the customer''s own cloud data warehouse (query-based, with no full data ingestion into Hashboard infrastructure). Hashboard is SOC 2 Type II certified and supports HIPAA compliance with BAAs. Hashboard was acquired by Hex Technologies.'
image: https://avatars.githubusercontent.com/u/143127110?v=4
layout: provider
modified: '2026-07-19'
name: Hashboard
nav: Providers
network: true
overview: 'Hashboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Business Intelligence, Analytics, and Data.


  Hashboard''s developer surface includes documentation, API reference, getting-started guide, CLI, authentication, changelog, engineering blog, and 16 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 15.1
      score: 13.6
      weight: 0.15
    base: 20.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 3.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 19.9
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
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hashboard/hashboard-2026-07-25T220743.png
security:
- kind: authentication
  name: Hashboard Authentication
  slug: hashboard-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hashboard Domain Security
  slug: hashboard-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hashboard
tags:
- Company
- B2B
- Business Intelligence
- Analytics
- Data
- BI-as-Code
- Dashboards
- Data Visualization
- Developer Tools
- CLI
website: https://hashboard.com
---

---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Management API for organizations, projects, environments, and operations
  name: Control API
  slug: control-api
- baseURL: https://api.scribase.com
  baseurl_source: declared
  description: 'Scribase API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Scribase API
  slug: scribase-com-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/scribase-com/rate-limits/scribase-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scribase-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scribase-com/plans/scribase-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scribase-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scribase-com/rules/scribase-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scribase-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scribase-com/json-ld/scribase-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scribase-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scribase-com/vocabulary/scribase-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scribase-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scribase-com/data-model/scribase-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scribase-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scribase-com/changelog/scribase-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scribase-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scribase-com/conventions/scribase-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scribase-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scribase-com/conventions/scribase-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scribase-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://scribase.com/security
- group: auth
  href: https://artifacts.apis.io/scribase-com/authentication/scribase-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scribase-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/scribase-com/conformance/scribase-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scribase-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scribase-com/llms/scribase-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scribase-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scribase-com/mcp/scribase-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scribase-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scribase-com/well-known/scribase-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scribase-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scribase-com/hosts/scribase-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scribase-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scribase-com/vendors/scribase-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scribase-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/scribase-com/packages/scribase-com-packages.yml
  title: ''
  type: SDKs
  url: packages/scribase-com-packages.yml
- group: build
  href: https://artifacts.apis.io/scribase-com/packages/scribase-com-packages.yml
  title: ''
  type: Packages
  url: packages/scribase-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scribase.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://scribase.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scribase.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://scribase.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://scribase.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://console.scribase.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scribase.com/docs/hosted
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.scribase.com`
- group: auth
  href: https://artifacts.apis.io/scribase-com/security/scribase-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scribase-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scribase-com/security/scribase-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scribase-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scribase-com/security/scribase-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scribase-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scribase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scribase.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://scribase.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://scribase.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://scribase.com/roadmap
created: '2026-11-23'
description: Scribase provides an agent‑first backend platform that lets developers quickly spin up full‑stack back‑ends with database, authentication, storage, real‑time, functions and AI‑agent integrations. It offers a free tier with unlimited time, paid plans from $5 per project per month, and tools such as MCP server, CLI, SDKs, and a console for managing projects. The service emphasizes exportability, security with row‑level security, and seamless integration with frameworks like Next.js, Expo, SvelteKit, and Flutter.
image: https://scribase.com/og-v2.png
json_schemas:
- name: GetV1AccountTokensResponse
  property_count: 8
  slug: scribase-com-get-v1-account-tokens-response
- name: GetV1OrganizationsOrgProjectsProjectEnvironmentsEnvBackupsRe
  property_count: 16
  slug: scribase-com-get-v1-organizations-org-projects-project-environments-env-backups-re
- name: PostV1ImportsRequest
  property_count: 11
  slug: scribase-com-post-v1-imports-request
- name: PostV1OrganizationsOrgProjectsProjectBackupsBackupidRestoreR2
  property_count: 10
  slug: scribase-com-post-v1-organizations-org-projects-project-backups-backupid-restore-r2
- name: PostV1OrganizationsOrgProjectsProjectEnvironmentsEnvQueuesQu
  property_count: 6
  slug: scribase-com-post-v1-organizations-org-projects-project-environments-env-queues-qu
- name: PostV1OrganizationsOrgProjectsProjectEnvironmentsEnvQueuesQu2
  property_count: 7
  slug: scribase-com-post-v1-organizations-org-projects-project-environments-env-queues-qu2
jsonld:
- class_count: 27
  name: Scribase Com Context
  property_count: 76
  slug: scribase-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.scribase.com requiring OAuth.
  name: Scribase MCP Server
  slug: scribase-com-mcp-yml
modified: '2026-11-23'
name: Scribase
nav: Providers
network: true
overview: 'Scribase is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Backend, Artificial Intelligence, Serverless, Database, and Authentication.


  The Scribase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scribase''s developer surface includes changelog, authentication, engineering blog, signup flow, getting-started guide, documentation, pricing, and 28 more developer resources.'
plans:
- name: Scribase Plans Pricing
  plan_count: 5
  slug: scribase-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 18
  name: Scribase Rate Limits
  slug: scribase-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Scribase API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: scribase-com-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 51.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Scribase Authentication
  slug: scribase-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Scribase Domain Security
  slug: scribase-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scribase Vulnerability Disclosure
  slug: scribase-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Scribase Trust Center
  slug: scribase-com-trust-center
  summary_line: SOC 2, HIPAA
slug: scribase-com
tags:
- Backend
- Artificial Intelligence
- Serverless
- Database
- Authentication
website: https://scribase.com/
---

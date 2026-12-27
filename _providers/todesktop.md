---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 30.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.todesktop.com/v1
  baseurl_source: declared
  description: 'REST API for ToDesktop for Electron apps: check whether a build is released, list released builds for an app, read build metadata, read and edit custom build labels, release a build for distribution, '
  name: ToDesktop API
  slug: todesktop-api
artifact_total: 17
asyncapis:
- description: ''
  name: Todesktop Webhooks
  slug: todesktop-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/todesktop/plans/todesktop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/todesktop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/todesktop/rules/todesktop-rules.yml
  title: ''
  type: Spectral
  url: rules/todesktop-rules.yml
- group: design
  href: https://artifacts.apis.io/todesktop/json-ld/todesktop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/todesktop-context.jsonld
- group: design
  href: https://artifacts.apis.io/todesktop/vocabulary/todesktop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/todesktop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/todesktop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/todesktop/asyncapi/todesktop-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/todesktop-webhooks.yml
- group: design
  href: https://artifacts.apis.io/todesktop/data-model/todesktop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/todesktop-data-model.yml
- group: build
  href: https://artifacts.apis.io/todesktop/cli/todesktop-cli.yml
  title: ''
  type: CLI
  url: cli/todesktop-cli.yml
- group: operate
  href: https://artifacts.apis.io/todesktop/changelog/todesktop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/todesktop-changelog.yml
- group: design
  href: https://artifacts.apis.io/todesktop/conventions/todesktop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/todesktop-conventions.yml
- group: auth
  href: https://artifacts.apis.io/todesktop/authentication/todesktop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/todesktop-authentication.yml
- group: design
  href: https://artifacts.apis.io/todesktop/lifecycle/todesktop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/todesktop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/todesktop/errors/todesktop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/todesktop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/todesktop/conformance/todesktop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/todesktop-conformance.yml
- group: auth
  href: https://artifacts.apis.io/todesktop/well-known/todesktop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/todesktop-security.txt
- group: agent
  href: https://artifacts.apis.io/todesktop/well-known/todesktop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/todesktop-well-known.yml
- group: other
  href: https://artifacts.apis.io/todesktop/hosts/todesktop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/todesktop-hosts.yml
- group: build
  href: https://artifacts.apis.io/todesktop/integrations/todesktop-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/todesktop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/todesktop/vendors/todesktop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/todesktop-vendors.yml
- group: build
  href: https://artifacts.apis.io/todesktop/packages/todesktop-packages.yml
  title: ''
  type: SDKs
  url: packages/todesktop-packages.yml
- group: build
  href: https://artifacts.apis.io/todesktop/packages/todesktop-packages.yml
  title: ''
  type: Packages
  url: packages/todesktop-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.todesktop.com/
- group: auth
  title: ''
  type: Security
  url: https://www.todesktop.com/security
- group: auth
  href: https://artifacts.apis.io/todesktop/security/todesktop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/todesktop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/todesktop/security/todesktop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/todesktop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.todesktop.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.todesktop.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.todesktop.com/electron/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.todesktop.com/builder/docs/introduction/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.todesktop.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.todesktop.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ToDesktop
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.todesktop.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.todesktop.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.todesktop.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.todesktop.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.todesktop.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.todesktop.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.todesktop.com/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.todesktop.com/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.todesktop.com/security
created: '2026-12-24'
description: ToDesktop is a Y Combinator-backed platform for turning web apps and Electron projects into native desktop applications for macOS, Windows and Linux. ToDesktop Builder wraps an existing web app without native code, while ToDesktop for Electron supplies a CLI, a runtime library for auto-updates, cloud builds, code signing, notarization and distribution through app stores and Linux package repositories. A bearer-token REST API at api.todesktop.com lets teams read build metadata and release status, manage build labels, release builds programmatically and control download access, and release webhooks notify downstream systems.
json_schemas:
- name: GetV1DownloadaccessResponse
  property_count: 2
  slug: todesktop-get-v1-downloadaccess-response
- name: PostV1RemovebuildlabelRequest
  property_count: 3
  slug: todesktop-post-v1-removebuildlabel-request
- name: PostV1SetbuildlabelRequest
  property_count: 4
  slug: todesktop-post-v1-setbuildlabel-request
- name: PutV1DownloadaccessRequest
  property_count: 2
  slug: todesktop-put-v1-downloadaccess-request
- name: PutV1DownloadaccessResponse
  property_count: 3
  slug: todesktop-put-v1-downloadaccess-response
jsonld:
- class_count: 9
  name: Todesktop Context
  property_count: 22
  slug: todesktop-context
layout: provider
modified: '2026-12-24'
name: ToDesktop
nav: Providers
network: true
overview: 'ToDesktop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Desktop Applications, Electron, Build Automation, and Software Distribution.


  The ToDesktop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ToDesktop''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: ToDesktop Plans Pricing
  plan_count: 4
  slug: todesktop-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: ToDesktop Rate Limits
  slug: todesktop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ToDesktop API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: todesktop-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    base: 49.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.92
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 50.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ToDesktop Authentication
  slug: todesktop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ToDesktop Domain Security
  slug: todesktop-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ToDesktop Vulnerability Disclosure
  slug: todesktop-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: control-download-access
  slug: todesktop-control-download-access
  url: https://artifacts.apis.io/todesktop/skills/todesktop-control-download-access.md
- name: manage-build-labels
  slug: todesktop-manage-build-labels
  url: https://artifacts.apis.io/todesktop/skills/todesktop-manage-build-labels.md
- name: release-build-from-ci
  slug: todesktop-release-build-from-ci
  url: https://artifacts.apis.io/todesktop/skills/todesktop-release-build-from-ci.md
slug: todesktop
tags:
- Company
- Desktop Applications
- Electron
- Build Automation
- Software Distribution
- Code Signing
- Auto Updates
- Developer Tools
website: https://www.todesktop.com
---

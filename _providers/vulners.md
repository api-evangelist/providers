---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://vulners.com
  baseurl_source: declared
  description: 'Vulners API as documented publicly: 53 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Vulners API
  slug: vulners-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/vulners/capabilities/vulners-capability-edges.yml
  title: Vulners Business Capability Map
  type: CapabilityMap
  url: capabilities/vulners-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vulners/plans/vulners-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vulners-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vulners/rules/vulners-rules.yml
  title: ''
  type: Spectral
  url: rules/vulners-rules.yml
- group: design
  href: https://artifacts.apis.io/vulners/json-ld/vulners-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vulners-context.jsonld
- group: design
  href: https://artifacts.apis.io/vulners/vocabulary/vulners-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vulners-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vulners/data-model/vulners-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vulners-data-model.yml
- group: build
  href: https://artifacts.apis.io/vulners/cli/vulners-cli.yml
  title: ''
  type: CLI
  url: cli/vulners-cli.yml
- group: design
  href: https://artifacts.apis.io/vulners/conventions/vulners-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vulners-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vulners/security/vulners-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vulners-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vulners/authentication/vulners-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vulners-authentication.yml
- group: design
  href: https://artifacts.apis.io/vulners/conformance/vulners-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vulners-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vulners/llms/vulners-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vulners-llms.txt
- group: auth
  href: https://artifacts.apis.io/vulners/well-known/vulners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vulners-security.txt
- group: auth
  href: https://artifacts.apis.io/vulners/well-known/vulners-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vulners-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/vulners/well-known/vulners-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vulners-well-known.yml
- group: other
  href: https://artifacts.apis.io/vulners/hosts/vulners-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vulners-hosts.yml
- group: other
  href: https://artifacts.apis.io/vulners/vendors/vulners-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vulners-vendors.yml
- group: build
  href: https://artifacts.apis.io/vulners/packages/vulners-packages.yml
  title: ''
  type: SDKs
  url: packages/vulners-packages.yml
- group: build
  href: https://artifacts.apis.io/vulners/packages/vulners-packages.yml
  title: ''
  type: Packages
  url: packages/vulners-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vulners.com
- group: start
  title: ''
  type: Login
  url: https://vulners.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vulnerscom
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.vulners.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vulners.com/docs/quickstart/
- group: auth
  href: https://artifacts.apis.io/vulners/security/vulners-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vulners-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vulners/security/vulners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vulners-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vulners.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vulners.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vulners.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://vulners.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://vulners.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vulners.com/legal/privacy-policy
created: '2026-11-16'
description: Vulners provides a vulnerability intelligence platform that aggregates CVE data, exploit information, and security advisories into a searchable graph. Their services include vulnerability assessment, exploit monitoring, alerts, and data sets for integration via API, helping security teams quickly understand and remediate threats across assets.
image: https://vulners.com/static/img/og/default-v1.jpg
json_schemas:
- name: PostApiV4AuditPackageGolangRequest
  property_count: 5
  slug: vulners-post-api-v4-audit-package-golang-request
- name: PostApiV4AuditPackageMavenRequest
  property_count: 5
  slug: vulners-post-api-v4-audit-package-maven-request
- name: PostApiV4AuditPackageNpmRequest
  property_count: 5
  slug: vulners-post-api-v4-audit-package-npm-request
- name: PostApiV4AuditPackagePipRequest
  property_count: 5
  slug: vulners-post-api-v4-audit-package-pip-request
- name: PostApiV4AuditPackagePoetryRequest
  property_count: 5
  slug: vulners-post-api-v4-audit-package-poetry-request
- name: PostApiV4AuditPackageUvRequest
  property_count: 5
  slug: vulners-post-api-v4-audit-package-uv-request
jsonld:
- class_count: 67
  name: Vulners Context
  property_count: 49
  slug: vulners-context
layout: provider
modified: '2026-11-16'
name: Vulners
nav: Providers
network: true
overview: 'Vulners is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Vulnerabilities, Intelligence, and Platform.


  The Vulners catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vulners'' developer surface includes CLI, authentication, changelog, getting-started guide, documentation, API reference, pricing, and 25 more developer resources.'
plans:
- name: Vulners Plans Pricing
  plan_count: 5
  slug: vulners-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Vulners API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 4
  slug: vulners-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 45.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.48
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 47.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vulners Authentication
  slug: vulners-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vulners Domain Security
  slug: vulners-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vulners Vulnerability Disclosure
  slug: vulners-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vulners
tags:
- Security
- Vulnerabilities
- Intelligence
- Platform
website: https://vulners.com/
---

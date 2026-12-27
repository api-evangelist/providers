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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SnagRelay provides a bug reporting tool API documented at the developer portal.
  name: SnagRelay API
  slug: snagrelay-api
- description: 'SnagRelay API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SnagRelay API
  slug: snagrelay-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/snagrelay-com/plans/snagrelay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snagrelay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snagrelay-com/rules/snagrelay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/snagrelay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/snagrelay-com/json-ld/snagrelay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snagrelay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/snagrelay-com/vocabulary/snagrelay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snagrelay-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snagrelay-com/data-model/snagrelay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snagrelay-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/snagrelay-com/changelog/snagrelay-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/snagrelay-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/snagrelay-com/authentication/snagrelay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snagrelay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/snagrelay-com/conformance/snagrelay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snagrelay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snagrelay-com/llms/snagrelay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snagrelay-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/snagrelay-com/well-known/snagrelay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snagrelay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/snagrelay-com/hosts/snagrelay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snagrelay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snagrelay-com/vendors/snagrelay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snagrelay-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snagrelay.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://snagrelay.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snagrelay.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://snagrelay.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.snagrelay.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://snagrelay.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://snagrelay.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.snagrelay.com/docs/project-setup/agent
- group: docs
  title: ''
  type: Documentation
  url: https://docs.snagrelay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.snagrelay.com\
- group: auth
  href: https://artifacts.apis.io/snagrelay-com/security/snagrelay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snagrelay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snagrelay-com/security/snagrelay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snagrelay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snagrelay.com/
coverage:
  checked: '2026-11-25'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://docs.snagrelay.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SnagRelay provides a bug reporting tool for QA, UAT and client testing. Testers can click Report, point out issues, attach screenshots, console errors, request details and steps. Reports are sent to Jira, Linear, GitHub, GitLab, Trello or Azure DevOps. The platform also supports WordPress and React Native, and can be accessed via MCP.
image: https://snagrelay.com/og-image.png
json_schemas:
- name: GetApiReportsReportidExportResponse
  property_count: 1
  slug: snagrelay-com-get-api-reports-reportid-export-response
- name: PostV1OrdersResponse
  property_count: 1
  slug: snagrelay-com-post-v1-orders-response
jsonld:
- class_count: 2
  name: Snagrelay Com Context
  property_count: 1
  slug: snagrelay-com-context
layout: provider
modified: '2026-11-24'
name: SnagRelay
nav: Providers
network: true
overview: 'SnagRelay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Bug Reporting, QA Tools, UAT, Issue Tracker Integration, and Chrome Extension.


  The SnagRelay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SnagRelay''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: SnagRelay Plans Pricing
  plan_count: 4
  slug: snagrelay-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: SnagRelay API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: snagrelay-com-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 38.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.21
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SnagRelay Authentication
  slug: snagrelay-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SnagRelay Domain Security
  slug: snagrelay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SnagRelay Vulnerability Disclosure
  slug: snagrelay-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: snagrelay-com
tags:
- Bug Reporting
- QA Tools
- UAT
- Issue Tracker Integration
- Chrome Extension
- WordPress Plugin
- No‑code Reporting
website: https://snagrelay.com/
---

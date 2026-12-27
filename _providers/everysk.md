---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Reference documentation for the Everysk REST API providing endpoints for investment operations automation.
  name: Everysk REST API
  slug: everysk-rest-api
- baseURL: https://api.everysk.com
  baseurl_source: declared
  description: Everysk API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Everysk API
  slug: everysk-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/everysk/rules/everysk-rules.yml
  title: ''
  type: Spectral
  url: rules/everysk-rules.yml
- group: design
  href: https://artifacts.apis.io/everysk/json-ld/everysk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everysk-context.jsonld
- group: design
  href: https://artifacts.apis.io/everysk/vocabulary/everysk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everysk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/everysk/data-model/everysk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everysk-data-model.yml
- group: auth
  href: https://artifacts.apis.io/everysk/authentication/everysk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everysk-authentication.yml
- group: design
  href: https://artifacts.apis.io/everysk/conformance/everysk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everysk-conformance.yml
- group: other
  href: https://artifacts.apis.io/everysk/hosts/everysk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everysk-hosts.yml
- group: other
  href: https://artifacts.apis.io/everysk/vendors/everysk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everysk-vendors.yml
- group: build
  href: https://artifacts.apis.io/everysk/packages/everysk-packages.yml
  title: ''
  type: SDKs
  url: packages/everysk-packages.yml
- group: build
  href: https://artifacts.apis.io/everysk/packages/everysk-packages.yml
  title: ''
  type: Packages
  url: packages/everysk-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.everysk.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://everysk.com/category/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/everysk
- group: auth
  href: https://artifacts.apis.io/everysk/security/everysk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everysk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everysk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.everysk.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.everysk.com/
- group: company
  title: ''
  type: Blog
  url: https://everysk.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everysk.com/legal-pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everysk.com/legal-pages/terms
- group: operate
  title: ''
  type: Support
  url: https://everysk.com/contact
created: '2026-12-01'
description: Everysk provides an AI‑embedded automation platform for investment operations, serving private equity firms, hedge funds, asset managers, and other capital‑market participants. The platform combines agentic AI with workflow automation to streamline repetitive tasks, improve data accuracy, and scale operations without adding headcount. Everysk offers pre‑built use cases, customizable workflows, and integrations with existing systems, delivering audit‑ready processes and real‑time monitoring across multi‑asset portfolios.
image: https://framerusercontent.com/images/JCfiXlNFgLQGQbgoRwFbHWxm0.png
json_schemas:
- name: PostV2ReportsSynchronousRequest
  property_count: 7
  slug: everysk-post-v2-reports-synchronous-request
- name: PostV2WorkflowsResponse
  property_count: 1
  slug: everysk-post-v2-workflows-response
- name: PostV2WorkflowsWrkfP95Olo61Ogm5Nwfn3W4Iml7RsRunResponse
  property_count: 2
  slug: everysk-post-v2-workflows-wrkf-p95-olo61-ogm5-nwfn3-w4-iml7-rs-run-response
- name: PostWorkflowsPartialRequest
  property_count: 10
  slug: everysk-post-workflows-partial-request
- name: PostWorkflowsRequest
  property_count: 11
  slug: everysk-post-workflows-request
- name: PutWorkflowsIdRequest
  property_count: 12
  slug: everysk-put-workflows-id-request
jsonld:
- class_count: 115
  name: Everysk Context
  property_count: 76
  slug: everysk-context
layout: provider
modified: '2026-12-01'
name: Everysk
nav: Providers
network: true
overview: 'Everysk is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Investment Operations, Capital Markets, and Automation.


  The Everysk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Everysk''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 16 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Everysk API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 6
  slug: everysk-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 29.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.13
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 41.9
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Everysk Authentication
  slug: everysk-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Everysk Domain Security
  slug: everysk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: everysk
tags:
- Company
- Artificial Intelligence
- Investment Operations
- Capital Markets
- Automation
website: https://everysk.com/
---

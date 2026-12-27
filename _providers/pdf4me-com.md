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
  band: agent-aware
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
    operation_distinctiveness: distinct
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
  score: 18.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.pdf4me.com
  baseurl_source: declared
  description: 'PDF4me API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PDF4me API
  slug: pdf4me-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/pdf4me-com/plans/pdf4me-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdf4me-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pdf4me-com/rules/pdf4me-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pdf4me-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pdf4me-com/json-ld/pdf4me-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdf4me-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdf4me-com/vocabulary/pdf4me-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdf4me-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdf4me-com/data-model/pdf4me-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdf4me-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/pdf4me-com/cli/pdf4me-com-cli.yml
  title: ''
  type: CLI
  url: cli/pdf4me-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/pdf4me-com/authentication/pdf4me-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdf4me-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pdf4me-com/conformance/pdf4me-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdf4me-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdf4me-com/llms/pdf4me-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdf4me-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pdf4me-com/hosts/pdf4me-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdf4me-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdf4me-com/vendors/pdf4me-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdf4me-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/pdf4me-com/packages/pdf4me-com-packages.yml
  title: ''
  type: SDKs
  url: packages/pdf4me-com-packages.yml
- group: build
  href: https://artifacts.apis.io/pdf4me-com/packages/pdf4me-com-packages.yml
  title: ''
  type: Packages
  url: packages/pdf4me-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.pdf4me.com/support/home
- group: auth
  title: ''
  type: Security
  url: https://pdf4me.com/products/security/
- group: start
  title: ''
  type: Login
  url: https://pdf4me.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pdf4me
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pdf4me.com/general-guidelines/getting-started-api-portal/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.pdf4me.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pdf4me.com</a
- group: auth
  href: https://artifacts.apis.io/pdf4me-com/security/pdf4me-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdf4me-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdf4me.com/
coverage:
  checked: '2026-11-20'
  detail: Provider documentation is HTML without a published OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://developer.pdf4me.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PDF4me provides free PDF tools, automation, and document APIs for converting, editing, signing, and processing PDFs online. The platform offers a suite of services for developers to integrate PDF functionality into their applications, supporting worldwide usage with a focus on ease of use and robust features.
json_schemas:
- name: PostApiV2CompressimageRequest
  property_count: 4
  slug: pdf4me-com-post-api-v2-compressimage-request
- name: PostApiV2CompressimageResponse
  property_count: 2
  slug: pdf4me-com-post-api-v2-compressimage-response
- name: PostApiV2FillpdfformRequest
  property_count: 7
  slug: pdf4me-com-post-api-v2-fillpdfform-request
jsonld:
- class_count: 3
  name: Pdf4Me Com Context
  property_count: 11
  slug: pdf4me-com-context
layout: provider
modified: '2026-11-20'
name: PDF4me
nav: Providers
network: true
overview: 'PDF4me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Documents, Automation, and Tools.


  The PDF4me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PDF4me''s developer surface includes CLI, authentication, support, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: PDF4me Plans Pricing
  plan_count: 6
  slug: pdf4me-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: PDF4me API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: pdf4me-com-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 37.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 58.1
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PDF4me Authentication
  slug: pdf4me-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PDF4me Domain Security
  slug: pdf4me-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdf4me-com
tags:
- PDF
- Documents
- Automation
- Tools
website: https://pdf4me.com/
---

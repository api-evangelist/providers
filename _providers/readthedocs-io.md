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
api_count: 1
apis:
- baseURL: https://app.readthedocs.com
  baseurl_source: declared
  description: Read the Docs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Read the Docs API
  slug: readthedocs-io-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/readthedocs-io/plans/readthedocs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/readthedocs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/readthedocs-io/rules/readthedocs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/readthedocs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/readthedocs-io/json-ld/readthedocs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/readthedocs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/readthedocs-io/vocabulary/readthedocs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/readthedocs-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/readthedocs-io/data-model/readthedocs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/readthedocs-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/readthedocs-io/changelog/readthedocs-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/readthedocs-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/readthedocs-io/authentication/readthedocs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/readthedocs-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/readthedocs-io/conformance/readthedocs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/readthedocs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/readthedocs-io/llms/readthedocs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/readthedocs-io-llms.txt
- group: other
  href: https://artifacts.apis.io/readthedocs-io/hosts/readthedocs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/readthedocs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/readthedocs-io/vendors/readthedocs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/readthedocs-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.readthedocs.com/
- group: start
  title: ''
  type: Login
  url: https://app.readthedocs.com/accounts/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.readthedocs.com/platform/stable/guides/setup/index.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.readthedocs.com/platform/stable/reference/cdn.html
- group: auth
  href: https://artifacts.apis.io/readthedocs-io/security/readthedocs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readthedocs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://about.readthedocs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.readthedocs.io
- group: company
  title: ''
  type: Blog
  url: https://about.readthedocs.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://about.readthedocs.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.readthedocs.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.readthedocs.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://about.readthedocs.com/company/
coverage:
  checked: '2026-12-24'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC spec was found.
  evidence:
  - status: 404
    url: https://about.readthedocs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Read the Docs provides a full‑featured documentation deployment platform for open‑source and commercial projects. It hosts, builds, and serves documentation, offering features like versioned builds, PDF/EPUB output, search, SSO integration, and custom domain support. The service powers thousands of projects across the Python, data‑science, and broader software ecosystems, enabling teams to focus on content while Read the Docs handles the infrastructure.
image: https://about.readthedocs.com/images/logo-opengraph.png
json_schemas:
- name: GetApiV3ProjectsPipBuildsBuildidResponse
  property_count: 14
  slug: readthedocs-io-get-api-v3-projects-pip-builds-buildid-response
- name: GetApiV3ProjectsPipRedirects1Response
  property_count: 13
  slug: readthedocs-io-get-api-v3-projects-pip-redirects1-response
- name: GetApiV3ProjectsPipResponse
  property_count: 19
  slug: readthedocs-io-get-api-v3-projects-pip-response
- name: GetApiV3ProjectsPipVersionsStableResponse
  property_count: 14
  slug: readthedocs-io-get-api-v3-projects-pip-versions-stable-response
- name: GetApiV3ProjectsPypaPipSharing1Response
  property_count: 11
  slug: readthedocs-io-get-api-v3-projects-pypa-pip-sharing1-response
- name: PostApiV3ProjectsResponse
  property_count: 17
  slug: readthedocs-io-post-api-v3-projects-response
jsonld:
- class_count: 27
  name: Readthedocs Io Context
  property_count: 68
  slug: readthedocs-io-context
layout: provider
modified: '2026-12-24'
name: Read the Docs
nav: Providers
network: true
overview: 'Read the Docs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Documentation Hosting, Developer Tools, CDN, Private Documentation, and Team Management.


  The Read the Docs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Read the Docs'' developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: Read the Docs Plans Pricing
  plan_count: 4
  slug: readthedocs-io-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Read the Docs API Rules
  rule_count: 48
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 10
  slug: readthedocs-io-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 43.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Read the Docs Authentication
  slug: readthedocs-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Read the Docs Domain Security
  slug: readthedocs-io-domain-security
  summary_line: TLSv1.3
slug: readthedocs-io
tags:
- Documentation Hosting
- Developer Tools
- CDN
- Private Documentation
- Team Management
- Open Source Support
website: https://about.readthedocs.com/
---

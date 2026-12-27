---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: false
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: 制造业管理工具箱 · Manufacturing Management Toolkit API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: 制造业管理工具箱 · Manufacturing Management Toolkit API
  slug: ngrok-free-dev-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/ngrok-free-dev/well-known/ngrok-free-dev-ngrok-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ngrok-free-dev-ngrok-security.txt
- group: agent
  href: https://artifacts.apis.io/ngrok-free-dev/well-known/ngrok-free-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ngrok-free-dev-well-known.yml
- group: design
  href: https://artifacts.apis.io/ngrok-free-dev/rules/ngrok-free-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/ngrok-free-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/ngrok-free-dev/json-ld/ngrok-free-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ngrok-free-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/ngrok-free-dev/vocabulary/ngrok-free-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ngrok-free-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ngrok-free-dev/data-model/ngrok-free-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ngrok-free-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/ngrok-free-dev/conformance/ngrok-free-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ngrok-free-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ngrok-free-dev/llms/ngrok-free-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ngrok-free-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/ngrok-free-dev/hosts/ngrok-free-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ngrok-free-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ngrok.com/tos
- group: operate
  title: ''
  type: Support
  url: https://ngrok.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ngrok.com/
- group: auth
  title: ''
  type: Security
  url: https://ngrok.com/security
- group: build
  title: ''
  type: SDKs
  url: https://ngrok.com/blog/tag/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ngrok.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://ngrok.com/press
- group: start
  title: ''
  type: Login
  url: https://dashboard.ngrok.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ngrok
- group: docs
  title: ''
  type: Documentation
  url: https://ngrok.com/docs/start
- group: operate
  title: ''
  type: ChangeLog
  url: https://ngrok.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://ngrok.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ngrok.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ngrok.com/
- group: docs
  title: ''
  type: APIReference
  url: https://ngrok.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://ngrok-free.dev/
- group: auth
  href: https://artifacts.apis.io/ngrok-free-dev/security/ngrok-free-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ngrok-free-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ngrok-free-dev/security/ngrok-free-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ngrok-free-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ngrok-free-dev/security/ngrok-free-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ngrok-free-dev-domain-security.yml
created: '2026-12-24'
description: '制造业管理工具箱 · Manufacturing Management Toolkit is a Chinese-language manufacturing management tool set listed in the official MCP Registry (harvest source: mcp-registry) as a remote Model Context Protocol server. It is served from a subdomain of ngrok-free.dev, ngrok''s shared free-tier tunnel domain, so it has no domain of its own. The bare ngrok-free.dev root redirects to ngrok.com, a separate company, so it is not this toolkit''s website. No operator, company website, documentation or pricing page naming the toolkit could be found.'
image: https://ngrok.com/assets/home/og-image.png
json_schemas:
- name: GetAbuseReportsResponse
  property_count: 7
  slug: ngrok-free-dev-get-abuse-reports-response
- name: GetApiRequestsHttpResponse
  property_count: 8
  slug: ngrok-free-dev-get-api-requests-http-response
- name: GetApiResponse
  property_count: 6
  slug: ngrok-free-dev-get-api-response
- name: GetApiStatusResponse
  property_count: 4
  slug: ngrok-free-dev-get-api-status-response
- name: PostAbuseReportsResponse
  property_count: 7
  slug: ngrok-free-dev-post-abuse-reports-response
- name: PostApiRequestsHttpResponse
  property_count: 8
  slug: ngrok-free-dev-post-api-requests-http-response
jsonld:
- class_count: 10
  name: Ngrok Free Dev Context
  property_count: 24
  slug: ngrok-free-dev-context
layout: provider
modified: '2026-12-24'
name: 制造业管理工具箱 · Manufacturing Management Toolkit
nav: Providers
network: true
overview: '制造业管理工具箱 · Manufacturing Management Toolkit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Manufacturing, Manufacturing Management, and China.


  The 制造业管理工具箱 · Manufacturing Management Toolkit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  制造业管理工具箱 · Manufacturing Management Toolkit''s developer surface includes support, documentation, changelog, engineering blog, pricing, API reference, and 22 more developer resources.'
plans:
- name: 制造业管理工具箱 · Manufacturing Management Toolkit Plans Pricing
  plan_count: 0
  slug: ngrok-free-dev-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: 制造业管理工具箱 · Manufacturing Management Toolkit API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: ngrok-free-dev-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 40.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 85.7
    operational_transparency: 42.9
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
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 制造业管理工具箱 · Manufacturing Management Toolkit Domain Security
  slug: ngrok-free-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: 制造业管理工具箱 · Manufacturing Management Toolkit Vulnerability Disclosure
  slug: ngrok-free-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: 制造业管理工具箱 · Manufacturing Management Toolkit Trust Center
  slug: ngrok-free-dev-trust-center
  summary_line: trust center published
slug: ngrok-free-dev
tags:
- Company
- MCP
- Manufacturing
- Manufacturing Management
- China
website: https://ngrok-free.dev/
---

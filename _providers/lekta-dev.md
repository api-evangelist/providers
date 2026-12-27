---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public HTTP API providing audit scores and readability metrics.
  name: Lekta API
  slug: lekta-api
- description: 'Lekta API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Lekta API
  slug: lekta-dev-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/lekta-dev/plans/lekta-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lekta-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lekta-dev/rules/lekta-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/lekta-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/lekta-dev/json-ld/lekta-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lekta-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/lekta-dev/vocabulary/lekta-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lekta-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lekta-dev/data-model/lekta-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lekta-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/lekta-dev/conformance/lekta-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lekta-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lekta-dev/llms/lekta-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lekta-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/lekta-dev/mcp/lekta-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lekta-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lekta-dev/well-known/lekta-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lekta-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/lekta-dev/hosts/lekta-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lekta-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/lekta-dev/vendors/lekta-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lekta-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://lekta.dev/en/login
- group: auth
  href: https://artifacts.apis.io/lekta-dev/security/lekta-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lekta-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lekta.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://lekta.dev/en/learn
- group: docs
  title: ''
  type: APIReference
  url: https://lekta.dev/en/api
- group: start
  title: ''
  type: GettingStarted
  url: https://lekta.dev/en/learn
- group: operate
  title: ''
  type: Support
  url: https://lekta.dev/en/contact
- group: company
  title: ''
  type: Blog
  url: https://lekta.dev/en/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lektadev
- group: commercial
  title: ''
  type: Pricing
  url: https://lekta.dev/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lekta.dev/en/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lekta.dev/en/legal
created: '2026-11-15'
description: Lekta provides an AI‑driven audit platform that evaluates how well web pages are readable by large language models. The service offers a free tier for daily audits, detailed JSON reports, and a public API that returns audit scores, content analysis, and compliance data. Documentation includes guides on machine‑readability, crawler policies, and integration examples. Lekta aims to help developers improve AI accessibility and SEO by exposing structured readability metrics.
image: https://lekta.dev/og/site-en.png
json_schemas:
- name: GetApiBadgeTokenResponse
  property_count: 2
  slug: lekta-dev-get-api-badge-token-response
- name: GetApiV1AuditResponse
  property_count: 4
  slug: lekta-dev-get-api-v1-audit-response
- name: GetApiV1AuditsResponse
  property_count: 11
  slug: lekta-dev-get-api-v1-audits-response
- name: GetApiV1MeResponse
  property_count: 3
  slug: lekta-dev-get-api-v1-me-response
jsonld:
- class_count: 4
  name: Lekta Dev Context
  property_count: 17
  slug: lekta-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at lekta.dev.
  name: Lekta MCP Server
  slug: lekta-dev-mcp-yml
modified: '2026-11-15'
name: Lekta
nav: Providers
network: true
overview: 'Lekta is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Audit, Readability, SEO, and Platform.


  The Lekta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lekta''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Lekta Plans Pricing
  plan_count: 1
  slug: lekta-dev-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Lekta API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: lekta-dev-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 35.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 24.6
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lekta-dev/lekta-dev-2026-12-08T224332.png
security:
- kind: domain-security
  name: Lekta Domain Security
  slug: lekta-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lekta-dev
tags:
- Artificial Intelligence
- Audit
- Readability
- SEO
- Platform
website: https://lekta.dev/
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for TopClozer's MCP and HTTP endpoints, describing capabilities and transports.
  name: TopClozer API
  slug: topclozer-api
- baseURL: https://topclozer.com
  baseurl_source: declared
  description: TopClozer API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: TopClozer API
  slug: topclozer-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/topclozer-com/plans/topclozer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/topclozer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/topclozer-com/rules/topclozer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/topclozer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/topclozer-com/json-ld/topclozer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/topclozer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/topclozer-com/vocabulary/topclozer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/topclozer-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/topclozer-com/data-model/topclozer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/topclozer-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/topclozer-com/changelog/topclozer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/topclozer-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://topclozer.com/security
- group: design
  href: https://artifacts.apis.io/topclozer-com/conformance/topclozer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topclozer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/topclozer-com/llms/topclozer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topclozer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/topclozer-com/hosts/topclozer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/topclozer-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://topclozer.com/security
- group: start
  title: ''
  type: Login
  url: https://topclozer.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://topclozer.com/changelog
- group: auth
  href: https://artifacts.apis.io/topclozer-com/security/topclozer-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/topclozer-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/topclozer-com/security/topclozer-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/topclozer-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/topclozer-com/security/topclozer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topclozer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://topclozer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://topclozer.com/platform/api
- group: docs
  title: ''
  type: APIReference
  url: https://topclozer.com/platform/api
- group: commercial
  title: ''
  type: Pricing
  url: https://topclozer.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topclozer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topclozer.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://topclozer.com/blog
- group: operate
  title: ''
  type: Support
  url: https://topclozer.com/contact
coverage:
  checked: '2026-11-26'
  detail: Docs page renders via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://topclozer.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TopClozer provides an AI‑powered LinkedIn outreach platform that automates job‑related interactions, offering a catalog of agents, skills, and workflows. The service includes a Model Context Protocol (MCP) server exposing a REST API and webhooks for integration, along with hosted MCP documentation, pricing tiers, and a marketplace of ready‑made LinkedIn tools. It aims to streamline recruiting, sales, content creation, and networking tasks through AI‑driven sequences and a unified inbox.
image: https://topclozer.com/opengraph-image
json_schemas:
- name: GetApiV1CapabilitiesNameResponse
  property_count: 1
  slug: topclozer-com-get-api-v1-capabilities-name-response
- name: PostApiMcpRequest
  property_count: 4
  slug: topclozer-com-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 3
  slug: topclozer-com-post-api-mcp-response
- name: PostApiV1CapabilitiesNameRequest
  property_count: 1
  slug: topclozer-com-post-api-v1-capabilities-name-request
- name: PostApiV1CapabilitiesNameResponse
  property_count: 2
  slug: topclozer-com-post-api-v1-capabilities-name-response
- name: PostApiV1CapabilitiesRequest
  property_count: 3
  slug: topclozer-com-post-api-v1-capabilities-request
jsonld:
- class_count: 7
  name: Topclozer Com Context
  property_count: 11
  slug: topclozer-com-context
layout: provider
modified: '2026-11-26'
name: TopClozer
nav: Providers
network: true
overview: 'TopClozer is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LinkedIn, Outreach, Automation, and MCP.


  The TopClozer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TopClozer''s developer surface includes changelog, documentation, API reference, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: TopClozer Plans Pricing
  plan_count: 4
  slug: topclozer-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: TopClozer API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: topclozer-com-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 40.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TopClozer Domain Security
  slug: topclozer-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: TopClozer Vulnerability Disclosure
  slug: topclozer-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: TopClozer Trust Center
  slug: topclozer-com-trust-center
  summary_line: ISO 27001, GDPR
slug: topclozer-com
tags:
- Artificial Intelligence
- LinkedIn
- Outreach
- Automation
- MCP
website: https://topclozer.com/
---

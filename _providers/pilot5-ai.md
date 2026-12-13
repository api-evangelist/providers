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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: API for Pilot5 MCP connector allowing integration with various AI models via REST endpoints.
  name: Pilot5 MCP API
  slug: pilot5-mcp-api
- baseURL: https://api.pilot5.ai
  baseurl_source: declared
  description: 'Pilot5.ai API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Pilot5.ai API
  slug: pilot5-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/pilot5-ai/capabilities/pilot5-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/pilot5-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pilot5-ai/plans/pilot5-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pilot5-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pilot5-ai/rules/pilot5-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pilot5-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pilot5-ai/json-ld/pilot5-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pilot5-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pilot5-ai/vocabulary/pilot5-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pilot5-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pilot5-ai/data-model/pilot5-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pilot5-ai-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://pilot5.ai/security
- group: auth
  href: https://artifacts.apis.io/pilot5-ai/authentication/pilot5-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pilot5-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/pilot5-ai/conformance/pilot5-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pilot5-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pilot5-ai/llms/pilot5-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pilot5-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/pilot5-ai/well-known/pilot5-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pilot5-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/pilot5-ai/well-known/pilot5-ai-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pilot5-ai-portal-security.txt
- group: auth
  href: https://artifacts.apis.io/pilot5-ai/well-known/pilot5-ai-legal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pilot5-ai-legal-security.txt
- group: auth
  href: https://artifacts.apis.io/pilot5-ai/well-known/pilot5-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pilot5-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pilot5-ai/well-known/pilot5-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pilot5-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pilot5-ai/hosts/pilot5-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pilot5-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pilot5-ai/vendors/pilot5-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pilot5-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pilot5.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pilot5.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pilot5.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://pilot5.ai/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://pilot5.ai/blog/pilot5-for-india-setup
- group: auth
  href: https://artifacts.apis.io/pilot5-ai/security/pilot5-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pilot5-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pilot5-ai/security/pilot5-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pilot5-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pilot5.ai/
created: '2026-11-20'
description: Pilot5.ai is a deliberative AI platform that provides a panel of five independent AI models to analyze high‑stakes strategic decisions. The models reason, critique each other, and converge on a defensible recommendation, preserving dissent and citations for transparency. This enables organizations to make informed, defensible choices in complex scenarios.
image: https://pilot5.ai/opengraph-image?a83265875c52d648
json_schemas:
- name: GetV1ApiDeliberationsIdResponse
  property_count: 12
  slug: pilot5-ai-get-v1-api-deliberations-id-response
- name: GetV1ApiDeliberationsIdResultResponse
  property_count: 7
  slug: pilot5-ai-get-v1-api-deliberations-id-result-response
- name: PostHooksPilot5Request
  property_count: 4
  slug: pilot5-ai-post-hooks-pilot5-request
- name: PostV1ApiDeliberationsRequest
  property_count: 5
  slug: pilot5-ai-post-v1-api-deliberations-request
- name: PostV1ApiDeliberationsResponse
  property_count: 4
  slug: pilot5-ai-post-v1-api-deliberations-response
jsonld:
- class_count: 5
  name: Pilot5 Ai Context
  property_count: 20
  slug: pilot5-ai-context
layout: provider
modified: '2026-11-20'
name: Pilot5.ai
nav: Providers
network: true
overview: 'Pilot5.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Decision-Making, Platform, Enterprise, and Collaboration.


  The Pilot5.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pilot5.ai''s developer surface includes authentication, pricing, documentation, getting-started guide, and 21 more developer resources.'
plans:
- name: Pilot5.ai Plans Pricing
  plan_count: 5
  slug: pilot5-ai-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Pilot5.ai API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: pilot5-ai-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -7.6
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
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
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pilot5.ai Authentication
  slug: pilot5-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pilot5.ai Domain Security
  slug: pilot5-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pilot5.ai Vulnerability Disclosure
  slug: pilot5-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pilot5-ai
tags:
- Artificial Intelligence
- Decision-Making
- Platform
- Enterprise
- Collaboration
website: https://pilot5.ai/
---

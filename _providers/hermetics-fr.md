---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Hermetics Agentic Access
  operation_count: 12
  slug: hermetics-fr-agentic-access
  summary_line: 12 operations · 10 acting
api_count: 1
apis:
- baseURL: https://hermetics.fr
  baseurl_source: declared
  description: Official texts and obligations (read only).
  name: Hermetics Law API
  slug: hermetics-fr-law-api
- baseURL: https://hermetics.fr
  baseurl_source: declared
  description: The Model Context Protocol endpoint.
  name: Hermetics MCP API
  slug: hermetics-fr-mcp-api
- baseURL: https://hermetics.fr
  baseurl_source: declared
  description: Your register, analyses, requests and breaches (writes to your account).
  name: Hermetics Records API
  slug: hermetics-fr-records-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/hermetics-fr/capabilities/hermetics-fr-capability-edges.yml
  title: Hermetics Business Capability Map
  type: CapabilityMap
  url: capabilities/hermetics-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hermetics-fr/agentic-access/hermetics-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hermetics-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hermetics-fr/rules/hermetics-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/hermetics-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/hermetics-fr/json-ld/hermetics-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hermetics-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/hermetics-fr/vocabulary/hermetics-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hermetics-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hermetics-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hermetics-fr/data-model/hermetics-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hermetics-fr-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hermetics-fr/security/hermetics-fr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hermetics-fr-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/hermetics-fr/errors/hermetics-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hermetics-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hermetics-fr/conformance/hermetics-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hermetics-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hermetics-fr/llms/hermetics-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermetics-fr-llms.txt
- group: auth
  href: https://artifacts.apis.io/hermetics-fr/well-known/hermetics-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hermetics-fr-security.txt
- group: agent
  href: https://artifacts.apis.io/hermetics-fr/well-known/hermetics-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hermetics-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/hermetics-fr/hosts/hermetics-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hermetics-fr-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hermetics-fr/authentication/hermetics-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hermetics-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hermetics-fr/security/hermetics-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hermetics-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hermetics-fr/security/hermetics-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hermetics-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hermetics.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://hermetics.fr/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hermetics.fr/mcp#api
- group: start
  title: ''
  type: GettingStarted
  url: https://hermetics.fr/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://hermetics.fr/tarifs
- group: start
  title: ''
  type: SignUp
  url: https://hermetics.fr/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hermetics.fr/conditions-utilisation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hermetics.fr/politique-de-confidentialite
- group: operate
  title: ''
  type: Support
  url: https://hermetics.fr/contact
created: '2026-11-11'
description: Hermetics provides a GDPR compliance platform offering an online service, a MCP server, and an API on a single account. Users can start for free, with optional DPO designation for €530 per month. The service writes your GDPR register, tracks deadlines, and offers official text support.
image: https://hermetics.fr/og-hermetics-3.png
json_schemas:
- name: ToolResult
  property_count: 2
  slug: hermetics-fr-tool-result
jsonld:
- class_count: 2
  name: Hermetics Fr Context
  property_count: 3
  slug: hermetics-fr-context
layout: provider
modified: '2026-11-11'
name: Hermetics
nav: Providers
network: true
overview: 'Hermetics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Law API, MCP API, and Records API. Tagged areas include Company.


  The Hermetics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hermetics'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Hermetics API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: hermetics-fr-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 44.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/hermetics-fr/hermetics-fr-2026-12-08T214434.png
security:
- kind: authentication
  name: Hermetics Authentication
  slug: hermetics-fr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hermetics Domain Security
  slug: hermetics-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hermetics Vulnerability Disclosure
  slug: hermetics-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: hermetics-fr-gdpr
  slug: hermetics-fr-gdpr
  url: https://artifacts.apis.io/hermetics-fr/skills/hermetics-fr-gdpr.md
slug: hermetics-fr
tags:
- Company
website: https://hermetics.fr/
---

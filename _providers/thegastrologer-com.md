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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: false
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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for The Gastrologer tools and data
  name: The Gastrologer API
  slug: the-gastrologer-api
- description: The Gastrologer Group API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: The Gastrologer Group API
  slug: thegastrologer-com-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/thegastrologer-com/rules/thegastrologer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thegastrologer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thegastrologer-com/json-ld/thegastrologer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thegastrologer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thegastrologer-com/vocabulary/thegastrologer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thegastrologer-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thegastrologer-com/data-model/thegastrologer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thegastrologer-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/thegastrologer-com/security/thegastrologer-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/thegastrologer-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/thegastrologer-com/conformance/thegastrologer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thegastrologer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thegastrologer-com/llms/thegastrologer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thegastrologer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thegastrologer-com/mcp/thegastrologer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thegastrologer-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/thegastrologer-com/well-known/thegastrologer-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thegastrologer-com-security.txt
- group: agent
  href: https://artifacts.apis.io/thegastrologer-com/well-known/thegastrologer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thegastrologer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thegastrologer-com/hosts/thegastrologer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thegastrologer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thegastrologer-com/vendors/thegastrologer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thegastrologer-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thegastrologer.com/agent-tools/terms/
- group: company
  title: ''
  type: Newsroom
  url: https://thegastrologer.com/media/
- group: operate
  title: ''
  type: ChangeLog
  url: https://thegastrologer.com/changelog/
- group: auth
  href: https://artifacts.apis.io/thegastrologer-com/security/thegastrologer-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thegastrologer-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thegastrologer-com/security/thegastrologer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thegastrologer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thegastrologer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thegastrologer.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://thegastrologer.com/developers/
- group: operate
  title: ''
  type: Support
  url: https://thegastrologer.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thegastrologer.com/privacy/
created: '2026-11-25'
description: The Gastrologer Group provides physician‑created explanations, tools, and resources to help real patients understand digestive health. Their site offers clear, simple information on conditions such as IBS, GERD, colon cancer screening, and diet advice, alongside interactive tools for symptom tracking and education. Content is authored by gastroenterologists and reviewed for medical accuracy, aiming to empower patients with trustworthy, easy‑to‑read guidance.
image: https://thegastrologer.com/og/home.png
json_schemas:
- name: GetApiMcpResponse
  property_count: 2
  slug: thegastrologer-com-get-api-mcp-response
- name: GetApiPublicClaimsJsonResponse
  property_count: 4
  slug: thegastrologer-com-get-api-public-claims-json-response
- name: GetApiPublicModulesJsonResponse
  property_count: 7
  slug: thegastrologer-com-get-api-public-modules-json-response
- name: GetApiPublicVerifyResponse
  property_count: 4
  slug: thegastrologer-com-get-api-public-verify-response
- name: PostApiMcpClinicalRequest
  property_count: 2
  slug: thegastrologer-com-post-api-mcp-clinical-request
- name: PostApiMcpEvidenceRequest
  property_count: 2
  slug: thegastrologer-com-post-api-mcp-evidence-request
jsonld:
- class_count: 12
  name: Thegastrologer Com Context
  property_count: 14
  slug: thegastrologer-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at thegastrologer.com.
  name: The Gastrologer Group MCP Server
  slug: thegastrologer-com-mcp-yml
modified: '2026-11-25'
name: The Gastrologer Group
nav: Providers
network: true
overview: 'The Gastrologer Group is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Gastroenterology, Patient Education, and Tools.


  The The Gastrologer Group catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Gastrologer Group''s developer surface includes changelog, API reference, support, and 19 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: The Gastrologer Group API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: thegastrologer-com-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    base: 27.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 20.9
    discoverability: 78.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Gastrologer Group Domain Security
  slug: thegastrologer-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: The Gastrologer Group Vulnerability Disclosure
  slug: thegastrologer-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thegastrologer-com
tags:
- Company
- Health
- Gastroenterology
- Patient Education
- Tools
website: https://thegastrologer.com/
---

---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Developers can integrate with GateCore AI via its Managed Control Plane (MCP) documented at the developer portal.
  name: GateCore AI API
  slug: gatecore-ai-api
- baseURL: https://mcp.gatecoreai.com
  baseurl_source: declared
  description: 'GateCore AI API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: GateCore AI API
  slug: gatecoreai-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/gatecoreai-com/plans/gatecoreai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gatecoreai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gatecoreai-com/rules/gatecoreai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gatecoreai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gatecoreai-com/json-ld/gatecoreai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gatecoreai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gatecoreai-com/vocabulary/gatecoreai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gatecoreai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gatecoreai-com/data-model/gatecoreai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gatecoreai-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gatecoreai-com/changelog/gatecoreai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gatecoreai-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gatecoreai-com/authentication/gatecoreai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gatecoreai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gatecoreai-com/conformance/gatecoreai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gatecoreai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gatecoreai-com/llms/gatecoreai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gatecoreai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/gatecoreai-com/well-known/gatecoreai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatecoreai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/gatecoreai-com/well-known/gatecoreai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gatecoreai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gatecoreai-com/hosts/gatecoreai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gatecoreai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gatecoreai-com/vendors/gatecoreai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gatecoreai-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://gatecoreai.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://gatecoreai.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://gatecoreai.com/quickstart/
- group: auth
  href: https://artifacts.apis.io/gatecoreai-com/security/gatecoreai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gatecoreai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gatecoreai-com/security/gatecoreai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatecoreai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gatecoreai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gatecoreai.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://gatecoreai.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://gatecoreai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gatecoreai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gatecoreai.com/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://gatecoreai.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://gatecoreai.com/support.html
coverage:
  checked: '2026-11-09'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://gatecoreai.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GateCore AI provides a platform that lets organizations control AI agents' access, actions, and spending. It offers permissioned connections to data and tools, with clear pricing limits and security checks. The service includes a marketplace for AI integrations, detailed documentation for developers, and a managed control plane (MCP) for governing API usage. GateCore AI aims to give enterprises visibility and governance over AI-driven workflows, ensuring compliance and cost management.
image: https://gatecoreai.com/og-image-v1.png
json_schemas:
- name: GetV1ReceiptsRequestidResponse
  property_count: 5
  slug: gatecoreai-com-get-v1-receipts-requestid-response
- name: PostMcpRequest
  property_count: 4
  slug: gatecoreai-com-post-mcp-request
jsonld:
- class_count: 2
  name: Gatecoreai Com Context
  property_count: 9
  slug: gatecoreai-com-context
layout: provider
modified: '2026-11-09'
name: GateCore AI
nav: Providers
network: true
overview: 'GateCore AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Governance, Marketplace, and Security.


  The GateCore AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GateCore AI''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: GateCore AI Plans Pricing
  plan_count: 8
  slug: gatecoreai-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: GateCore AI API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: gatecoreai-com-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 39.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.24
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 41.2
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gatecoreai-com/gatecoreai-com-2026-12-08T211429.png
security:
- kind: authentication
  name: GateCore AI Authentication
  slug: gatecoreai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GateCore AI Domain Security
  slug: gatecoreai-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: GateCore AI Vulnerability Disclosure
  slug: gatecoreai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gatecoreai-com
tags:
- Artificial Intelligence
- Platform
- Governance
- Marketplace
- Security
- Enterprise
website: https://gatecoreai.com/
---

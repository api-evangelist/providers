---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: FreeToolHub offers a suite of browser‑based tools; the API surface is described in the Guides documentation.
  name: FreeToolHub API
  slug: freetoolhub-api
- description: 'FreeToolHub API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: FreeToolHub API
  slug: freetoolhub-org-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/freetoolhub-org/plans/freetoolhub-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freetoolhub-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/freetoolhub-org/rules/freetoolhub-org-rules.yml
  title: ''
  type: Spectral
  url: rules/freetoolhub-org-rules.yml
- group: design
  href: https://artifacts.apis.io/freetoolhub-org/json-ld/freetoolhub-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freetoolhub-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/freetoolhub-org/vocabulary/freetoolhub-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freetoolhub-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freetoolhub-org/data-model/freetoolhub-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freetoolhub-org-data-model.yml
- group: auth
  href: https://artifacts.apis.io/freetoolhub-org/security/freetoolhub-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/freetoolhub-org-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/freetoolhub-org/conformance/freetoolhub-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freetoolhub-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freetoolhub-org/llms/freetoolhub-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freetoolhub-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/freetoolhub-org/mcp/freetoolhub-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freetoolhub-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/freetoolhub-org/well-known/freetoolhub-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freetoolhub-org-security.txt
- group: agent
  href: https://artifacts.apis.io/freetoolhub-org/well-known/freetoolhub-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freetoolhub-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/freetoolhub-org/hosts/freetoolhub-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freetoolhub-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/freetoolhub-org/vendors/freetoolhub-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freetoolhub-org-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://freetoolhub.org/pricing-calculator/
- group: company
  title: ''
  type: Newsroom
  url: https://freetoolhub.org/press/
- group: docs
  title: ''
  type: Documentation
  url: https://freetoolhub.org/guides/
- group: auth
  href: https://artifacts.apis.io/freetoolhub-org/security/freetoolhub-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freetoolhub-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freetoolhub-org/security/freetoolhub-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freetoolhub-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freetoolhub.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freetoolhub.org/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freetoolhub.org/terms/
created: '2026-11-08'
description: FreeToolHub provides over 240 free professional web tools covering taxes, finance, business, art, image editing, and PDF tasks. All tools run 100% in the browser, ensuring your files never leave your device. No signup, login, or upload is required, and there is no watermark. The free tier allows up to five downloads or saves per day, while the optional Pro plan offers unlimited usage, batch processing, and white‑label exports.
image: https://freetoolhub.org/og-image.png
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: freetoolhub-org-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 9
  slug: freetoolhub-org-post-api-mcp-response
jsonld:
- class_count: 2
  name: Freetoolhub Org Context
  property_count: 13
  slug: freetoolhub-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at freetoolhub.org.
  name: FreeToolHub MCP Server
  slug: freetoolhub-org-mcp-yml
modified: '2026-11-08'
name: FreeToolHub
nav: Providers
network: true
overview: 'FreeToolHub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Browser-Based, No-Login, PDF, and Image Editing.


  The FreeToolHub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FreeToolHub''s developer surface includes pricing, documentation, and 19 more developer resources.'
plans:
- name: FreeToolHub Plans Pricing
  plan_count: 2
  slug: freetoolhub-org-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: FreeToolHub API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: freetoolhub-org-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 27.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.95
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 8.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 9.3
    discoverability: 70.0
    operational_transparency: 9.5
  previous_composite: 29.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freetoolhub-org/freetoolhub-org-2026-12-08T210808.png
security:
- kind: domain-security
  name: FreeToolHub Domain Security
  slug: freetoolhub-org-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: FreeToolHub Vulnerability Disclosure
  slug: freetoolhub-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: freetoolhub-org
tags:
- Browser-Based
- No-Login
- PDF
- Image Editing
website: https://freetoolhub.org/
---

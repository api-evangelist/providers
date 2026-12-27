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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Octura Solutions API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Octura Solutions API
  slug: octurasolutions-com-api
artifact_total: 10
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octurasolutions.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/octurasolutions-com/plans/octurasolutions-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octurasolutions-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/octurasolutions-com/rules/octurasolutions-com-rules.yml
  title: ''
  type: Spectral
  url: rules/octurasolutions-com-rules.yml
- group: design
  href: https://artifacts.apis.io/octurasolutions-com/json-ld/octurasolutions-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/octurasolutions-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/octurasolutions-com/vocabulary/octurasolutions-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octurasolutions-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/octurasolutions-com/data-model/octurasolutions-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octurasolutions-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://octurasolutions.com/security
- group: design
  href: https://artifacts.apis.io/octurasolutions-com/conformance/octurasolutions-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octurasolutions-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/octurasolutions-com/llms/octurasolutions-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octurasolutions-com-llms.txt
- group: other
  href: https://artifacts.apis.io/octurasolutions-com/a2a/octurasolutions-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/octurasolutions-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/octurasolutions-com/mcp/octurasolutions-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/octurasolutions-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/octurasolutions-com/well-known/octurasolutions-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/octurasolutions-com-security.txt
- group: auth
  href: https://artifacts.apis.io/octurasolutions-com/well-known/octurasolutions-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/octurasolutions-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/octurasolutions-com/well-known/octurasolutions-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octurasolutions-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/octurasolutions-com/hosts/octurasolutions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octurasolutions-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://octurasolutions.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://octurasolutions.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://octurasolutions.com/team
- group: docs
  title: ''
  type: Documentation
  url: https://dev.octurasolutions.com/
- group: auth
  href: https://artifacts.apis.io/octurasolutions-com/security/octurasolutions-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/octurasolutions-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/octurasolutions-com/security/octurasolutions-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/octurasolutions-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/octurasolutions-com/security/octurasolutions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octurasolutions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octurasolutions.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://octurasolutions.com/odoo-readiness-blueprint
- group: operate
  title: ''
  type: Support
  url: https://octurasolutions.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octurasolutions.com/privacy-policy
coverage:
  checked: '2026-11-19'
  detail: Developer portal at https://dev.octurasolutions.com/ provides documentation but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://dev.octurasolutions.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Octura Solutions is an Odoo implementation partner based in Sheridan, Wyoming, serving SMBs across North America, Europe, and MENA. They provide end‑to‑end ERP services including implementation, customization, migration, integration, hosting, and ongoing support, with a fixed‑price, go‑live guarantee and senior engineering teams.
image: https://octurasolutions.com/images/og-card.png
json_schemas:
- name: PostApiV1OrdersRequest
  property_count: 3
  slug: octurasolutions-com-post-api-v1-orders-request
- name: PostWebSessionAuthenticateRequest
  property_count: 3
  slug: octurasolutions-com-post-web-session-authenticate-request
jsonld:
- class_count: 2
  name: Octurasolutions Com Context
  property_count: 6
  slug: octurasolutions-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at octurasolutions.com.
  name: Octura Solutions MCP Server
  slug: octurasolutions-com-mcp-yml
modified: '2026-11-19'
name: Octura Solutions
nav: Providers
network: true
overview: 'Octura Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Odoo, ERP, Implementation, and Consulting.


  The Octura Solutions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Octura Solutions'' developer surface includes pricing, documentation, getting-started guide, support, and 22 more developer resources.'
plans:
- name: Octura Solutions Plans Pricing
  plan_count: 10
  slug: octurasolutions-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Octura Solutions API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: octurasolutions-com-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 36.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.9
  coverage:
    artifact_dirs: 17
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 21.1
    developer_ergonomics: 25.6
    discoverability: 78.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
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
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Octura Solutions Domain Security
  slug: octurasolutions-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Octura Solutions Vulnerability Disclosure
  slug: octurasolutions-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Octura Solutions Trust Center
  slug: octurasolutions-com-trust-center
  summary_line: SOC 2, GDPR
slug: octurasolutions-com
tags:
- Company
- Odoo
- ERP
- Implementation
- Consulting
website: https://octurasolutions.com/
---

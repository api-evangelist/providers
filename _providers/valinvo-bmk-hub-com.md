---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Valinvo Agentic Access
  operation_count: 3
  slug: valinvo-bmk-hub-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://valinvo.bmk-hub.com
  baseurl_source: declared
  description: Supported formats and versions.
  name: Valinvo Formats API
  slug: valinvo-bmk-hub-com-formats-api
- baseURL: https://valinvo.bmk-hub.com
  baseurl_source: declared
  description: Create e-invoices from JSON.
  name: Valinvo Invoices API
  slug: valinvo-bmk-hub-com-invoices-api
- baseURL: https://valinvo.bmk-hub.com
  baseurl_source: declared
  description: Validate existing e-invoices.
  name: Valinvo Validation API
  slug: valinvo-bmk-hub-com-validation-api
- baseURL: https://valinvo.bmk-hub.com/mcp
  baseurl_source: declared
  description: Hosted, stateless Streamable HTTP MCP endpoint with tools to validate e-invoices (from XML or an https URL), list the supported rule sets, detect an invoice format and create a test e-invoice as XML f
  name: Valinvo MCP Server
  slug: valinvo-bmk-hub-com-mcp-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/rate-limits/valinvo-bmk-hub-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/valinvo-bmk-hub-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/plans/valinvo-bmk-hub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valinvo-bmk-hub-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/changelog/valinvo-bmk-hub-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valinvo-bmk-hub-com-changelog.yml
- group: other
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/capabilities/valinvo-bmk-hub-com-capability-edges.yml
  title: Valinvo Business Capability Map
  type: CapabilityMap
  url: capabilities/valinvo-bmk-hub-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/agentic-access/valinvo-bmk-hub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valinvo-bmk-hub-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/rules/valinvo-bmk-hub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/valinvo-bmk-hub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/json-ld/valinvo-bmk-hub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/valinvo-bmk-hub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/vocabulary/valinvo-bmk-hub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/valinvo-bmk-hub-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/data-model/valinvo-bmk-hub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valinvo-bmk-hub-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://valinvo.bmk-hub.com/security
- group: design
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/errors/valinvo-bmk-hub-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valinvo-bmk-hub-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/conformance/valinvo-bmk-hub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valinvo-bmk-hub-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/well-known/valinvo-bmk-hub-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/valinvo-bmk-hub-com-security.txt
- group: agent
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/well-known/valinvo-bmk-hub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valinvo-bmk-hub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/hosts/valinvo-bmk-hub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valinvo-bmk-hub-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/authentication/valinvo-bmk-hub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valinvo-bmk-hub-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/security/valinvo-bmk-hub-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/valinvo-bmk-hub-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/valinvo-bmk-hub-com/security/valinvo-bmk-hub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valinvo-bmk-hub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valinvo.bmk-hub.com
- group: docs
  title: ''
  type: Documentation
  url: https://valinvo.bmk-hub.com/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valinvo.bmk-hub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valinvo.bmk-hub.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://valinvo.bmk-hub.com/contact
- group: docs
  title: ''
  type: APIReference
  url: https://valinvo.bmk-hub.com/api-reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://valinvo.bmk-hub.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://valinvo.bmk-hub.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://valinvo.bmk-hub.com/#pricing
created: '2026-12-02'
description: Valinvo offers a free validator and a REST API that validate and create XRechnung, Peppol BIS, ZUGFeRD / Factur-X and French-profile e-invoices against the official rule sets. Invoices are created from a single JSON request and checked against EN 16931 and each format's rules before they are returned, with field-level errors otherwise; validation answers carry an Ed25519-signed proof. Validation is open without a key and invoice creation works keyless on a small daily quota, with published EUR pricing tiers, and a hosted MCP server lets AI assistants validate invoices, detect formats, list rule sets and create test e-invoices. Valinvo is operated by BMK HUB in Skopje, North Macedonia.
image: https://valinvo.bmk-hub.com/static/og-image.png
json_schemas:
- name: CreateInvoiceRequest
  property_count: 2
  slug: valinvo-bmk-hub-com-create-invoice-request
- name: FormatsResponse
  property_count: 1
  slug: valinvo-bmk-hub-com-formats-response
- name: GeneratedInvoiceResponse
  property_count: 5
  slug: valinvo-bmk-hub-com-generated-invoice-response
- name: ValidationReport
  property_count: 4
  slug: valinvo-bmk-hub-com-validation-report
jsonld:
- class_count: 29
  name: Valinvo Bmk Hub Com Context
  property_count: 103
  slug: valinvo-bmk-hub-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at valinvo.bmk-hub.com requiring an API key; 5 tools listed.
  name: Valinvo MCP server
  slug: valinvo-mcp-server
modified: '2026-12-16'
name: Valinvo
nav: Providers
network: true
overview: 'Valinvo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Formats API, Invoices API, Validation API, and 1 more. Tagged areas include Company, E-Invoicing, Validation, Europe, and MCP.


  The Valinvo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valinvo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 21 more developer resources.'
plans:
- name: Valinvo Plans Pricing
  plan_count: 6
  slug: valinvo-bmk-hub-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Valinvo Rate Limits
  slug: valinvo-bmk-hub-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Valinvo API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 3
  slug: valinvo-bmk-hub-com-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.64
  coverage:
    artifact_dirs: 22
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 39.5
    discoverability: 78.3
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Valinvo Authentication
  slug: valinvo-bmk-hub-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Valinvo Domain Security
  slug: valinvo-bmk-hub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Valinvo Vulnerability Disclosure
  slug: valinvo-bmk-hub-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: valinvo-bmk-hub-com
tags:
- Company
- E-Invoicing
- Validation
- Europe
- MCP
- Peppol
- XRechnung
website: https://valinvo.bmk-hub.com
---

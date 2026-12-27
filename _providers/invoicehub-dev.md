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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: InvoiceHub Agentic Access
  operation_count: 1
  slug: invoicehub-dev-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Developer-first REST API for EU electronic invoicing.
  name: InvoiceHub API
  slug: invoicehub-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/invoicehub-dev/agentic-access/invoicehub-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invoicehub-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/invoicehub-dev/plans/invoicehub-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoicehub-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invoicehub-dev/rules/invoicehub-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/invoicehub-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/invoicehub-dev/vocabulary/invoicehub-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invoicehub-dev-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://invoicehub.dev/security
- group: design
  href: https://artifacts.apis.io/invoicehub-dev/errors/invoicehub-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invoicehub-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invoicehub-dev/conformance/invoicehub-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invoicehub-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invoicehub-dev/llms/invoicehub-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoicehub-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/invoicehub-dev/mcp/invoicehub-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/invoicehub-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/invoicehub-dev/mcp/invoicehub-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/invoicehub-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/invoicehub-dev/hosts/invoicehub-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invoicehub-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/invoicehub-dev/vendors/invoicehub-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invoicehub-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invoicehub.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://invoicehub.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invoicehub.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://invoicehub.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://invoicehub.dev/auth/login
- group: company
  title: ''
  type: Blog
  url: https://invoicehub.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://invoicehub.dev/docs
- group: auth
  href: https://artifacts.apis.io/invoicehub-dev/security/invoicehub-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/invoicehub-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/invoicehub-dev/security/invoicehub-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invoicehub-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invoicehub-dev/security/invoicehub-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicehub-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invoicehub.dev/
created: '2026-11-12'
description: InvoiceHub provides a REST API for validating, generating, and converting EU e‑invoices across multiple formats such as UBL, CII, XRechnung, and Factur‑X. Built on the EN 16931 European standard, the service offers free unlimited validation and paid tiers for generation and conversion. The platform includes a developer dashboard, comprehensive documentation, and client libraries, enabling seamless integration for businesses handling electronic invoicing compliance.
image: https://invoicehub.dev/opengraph-image?edba1db23c7898d3
layout: provider
mcp_servers:
- description: Remote MCP server at api.invoicehub.dev requiring an API key.
  name: InvoiceHub MCP Server
  slug: invoicehub-dev-mcp-yml
modified: '2026-11-12'
name: InvoiceHub
nav: Providers
network: true
overview: 'InvoiceHub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Invoicing, Validation, and EU.


  The InvoiceHub catalog on APIs.io includes 1 Spectral governance ruleset.


  InvoiceHub''s developer surface includes pricing, engineering blog, API reference, and 20 more developer resources.'
plans:
- name: InvoiceHub Plans Pricing
  plan_count: 4
  slug: invoicehub-dev-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: InvoiceHub API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: invoicehub-dev-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 28.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invoicehub-dev/invoicehub-dev-2026-12-08T221122.png
security:
- kind: domain-security
  name: InvoiceHub Domain Security
  slug: invoicehub-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: InvoiceHub Vulnerability Disclosure
  slug: invoicehub-dev-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: InvoiceHub Trust Center
  slug: invoicehub-dev-trust-center
  summary_line: GDPR
slug: invoicehub-dev
tags:
- Company
- Invoicing
- Validation
- EU
website: https://invoicehub.dev/
---

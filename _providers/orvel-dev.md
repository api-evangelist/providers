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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: orvel-dev Agentic Access
  operation_count: 30
  slug: orvel-dev-agentic-access
  summary_line: 30 operations · 9 acting
api_count: 2
apis:
- baseURL: https://facturx.orvel.dev
  baseurl_source: declared
  description: The e-invoicing API from orvel-dev — 14 operation(s) for e-invoicing.
  name: orvel-dev E Invoicing API
  phrasing_intents:
  - id: generate_v1_invoices_generate_post
    intent: Generate a Factur-X PDF or CII XML from JSON
    question: How do I turn an invoice JSON into a Factur-X PDF?
  - id: preview_xml_v1_invoices_preview_xml_post
    intent: Generate CII XML for an invoice (fast, no schematron)
    question: Can I get just the CII XML of an invoice without the schematron validation?
  - id: embed_v1_invoices_embed_post
    intent: Embed Factur-X XML into an existing PDF
    question: How do I embed the Factur-X XML into a PDF that's already printed?
  - id: validate_v1_invoices_validate_post
    intent: Validate a Factur-X PDF or XML
    question: Is this Factur-X PDF valid against the EN 16931 standard?
  - id: extract_v1_invoices_extract_post
    intent: Extract XML and fields from a Factur-X PDF
    question: How do I pull the embedded XML out of a Factur-X PDF?
  - id: invoice_schema_v1_schema_invoice_get
    intent: Get the invoice JSON schema
    question: What fields does an invoice JSON need to be valid?
  - id: options_schema_v1_schema_options_get
    intent: Get the generation options schema
    question: Which options can I pass when generating an invoice?
  - id: demo_v1_demo_get
    intent: Try the API with sample invoices
    question: Can I try the invoice generation API without an API key?
  phrasing_ops: 15
  slug: orvel-dev-e-invoicing-api
- baseURL: https://facturx.orvel.dev
  baseurl_source: declared
  description: The verification API from orvel-dev — 15 operation(s) for verification.
  name: orvel-dev Verification API
  phrasing_intents:
  - id: vat_v1_vat__vat__get
    intent: Check an EU VAT number against VIES
    question: Is a given VAT number valid in the EU?
  - id: siren_v1_siren__q__get
    intent: Look up a French business by SIREN, SIRET or name
    question: Can I find a French company by its SIREN or SIRET?
  - id: siret_normalize_v1_siret__siret__normalize_get
    intent: Validate and split a SIREN or SIRET
    question: Can I split a SIRET into its SIREN and company number parts?
  - id: iban_v1_iban__iban__get
    intent: Check an IBAN and its BIC
    question: Is this IBAN valid, and does it match the BIC?
  - id: address_v1_address_normalize_post
    intent: Normalise an EU postal address
    question: Can I standardise a French or German address to the official format?
  - id: phone_v1_phone__phone__get
    intent: Normalise a phone number to E.164
    question: Can I turn a phone number into international E.164 format?
  - id: email_v1_email__email__get
    intent: Check an email address for syntax and MX
    question: Is this email address valid and does it accept mail?
  - id: invoice_party_v1_invoice_party_post
    intent: Decide whether a party is invoice-ready
    question: Is a company ready to receive an invoice?
  phrasing_ops: 15
  slug: orvel-dev-verification-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/orvel-dev/capabilities/orvel-dev-capability-edges.yml
  title: orvel-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/orvel-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orvel-dev/agentic-access/orvel-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orvel-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/orvel-dev/plans/orvel-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orvel-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orvel-dev/rules/orvel-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/orvel-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/orvel-dev/json-ld/orvel-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orvel-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/orvel-dev/vocabulary/orvel-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orvel-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orvel-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orvel-dev/data-model/orvel-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orvel-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/orvel-dev/authentication/orvel-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orvel-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/orvel-dev/errors/orvel-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orvel-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orvel-dev/conformance/orvel-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orvel-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orvel-dev/mcp/orvel-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orvel-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orvel-dev/well-known/orvel-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orvel-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/orvel-dev/hosts/orvel-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orvel-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://access.orvel.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orvel.dev/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://facturx.orvel.dev/docs/pricing/
- group: start
  title: ''
  type: Login
  url: https://orvel.dev/admin/login
- group: docs
  title: ''
  type: Documentation
  url: https://facturx.orvel.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://facturx.orvel.dev/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/orvel-dev/security/orvel-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orvel-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orvel.dev/
- group: commercial
  href: https://artifacts.apis.io/orvel-dev/terms/orvel-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orvel-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orvel-dev/privacy/orvel-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orvel-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orvel-dev/eligibility/orvel-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orvel-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/orvel-dev/data-license/orvel-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orvel-dev-data-license.yml
created: '2026-10-30'
description: Orvel provides e‑invoicing and accessibility tools for businesses operating in France and the EU. It offers ready‑to‑use solutions for mandatory e‑invoicing compliance (Factur‑X, CII, UBL) and the European Accessibility Act, delivered via browser, API, or AI‑assistant integrations. The platform includes a Factur‑X validator, an accessibility audit record, and developer tools, all hosted in the EU and built in Brittany, France.
finops:
- has_sources: true
  method: derived
  name: orvel-dev Finops
  primary_unit: ''
  service_category: ''
  slug: orvel-dev-finops
  template: true
image: https://orvel.dev/opengraph-image?c0b2f34618238454
json_schemas:
- name: AddressRequest
  property_count: 4
  slug: orvel-dev-address-request
- name: Body_embed_v1_invoices_embed_post
  property_count: 6
  slug: orvel-dev-body-embed-v1-invoices-embed-post
- name: Body_extract_v1_invoices_extract_post
  property_count: 1
  slug: orvel-dev-body-extract-v1-invoices-extract-post
- name: Body_validate_v1_invoices_validate_post
  property_count: 1
  slug: orvel-dev-body-validate-v1-invoices-validate-post
- name: ExtractOut
  property_count: 6
  slug: orvel-dev-extract-out
- name: InvoicePartyRequest
  property_count: 11
  slug: orvel-dev-invoice-party-request
- name: UsageOut
  property_count: 5
  slug: orvel-dev-usage-out
- name: ValidationOut
  property_count: 19
  slug: orvel-dev-validation-out
jsonld:
- class_count: 33
  name: Orvel Dev Context
  property_count: 188
  slug: orvel-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at facturx.orvel.dev.
  name: orvel-dev MCP Server
  slug: orvel-dev-mcp-yml
modified: '2026-10-30'
name: orvel-dev
nav: Providers
network: true
overview: 'orvel-dev publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: E Invoicing API and Verification API. Tagged areas include E-Invoicing, Accessibility, France, and EU.


  The orvel-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  orvel-dev''s developer surface includes authentication, pricing, documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: orvel-dev Plans Pricing
  plan_count: 3
  slug: orvel-dev-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: orvel-dev API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: orvel-dev-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.86
  coverage:
    artifact_dirs: 32
    catalog_earned: 69.0
    catalog_earned_first_party: 12.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 33.3
    contract_quality: 60.8
    developer_ergonomics: 38.8
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orvel-dev/orvel-dev-2026-11-03T140741.png
security:
- kind: authentication
  name: orvel-dev Authentication
  slug: orvel-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: orvel-dev Domain Security
  slug: orvel-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orvel-dev
tags:
- E-Invoicing
- Accessibility
- France
- EU
website: https://orvel.dev/
---

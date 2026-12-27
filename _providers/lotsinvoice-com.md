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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 1
  name: LotsInvoice Agentic Access
  operation_count: 92
  slug: lotsinvoice-com-agentic-access
  summary_line: 92 operations · 60 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lotsinvoice.com
  baseurl_source: declared
  description: The LotsInvoice REST API from LotsTech for creating, sending and tracking invoices, estimates, credit notes, recurring invoices, customers, items, taxes, templates, payments and reports across multipl
  name: LotsInvoice API
  slug: lotsinvoice-com-api
- description: Official remote Model Context Protocol server for LotsInvoice over Streamable HTTP, secured with OAuth 2.1 (PKCE and dynamic client registration) and listed in the official MCP Registry as com.lotsinv
  name: LotsInvoice MCP Server
  slug: lotsinvoice-mcp
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/lotsinvoice-com/agentic-access/lotsinvoice-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lotsinvoice-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lotsinvoice-com/conventions/lotsinvoice-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lotsinvoice-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lotsinvoice-com/conventions/lotsinvoice-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lotsinvoice-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lotsinvoice-com/errors/lotsinvoice-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotsinvoice-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lotsinvoice-com/integrations/lotsinvoice-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lotsinvoice-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/lotsinvoice-com/scopes/lotsinvoice-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lotsinvoice-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lotsinvoice-com/authentication/lotsinvoice-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lotsinvoice-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/lotsinvoice-com/capabilities/lotsinvoice-com-capability-edges.yml
  title: LotsInvoice Business Capability Map
  type: CapabilityMap
  url: capabilities/lotsinvoice-com-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotsinvoice.com/docs
- group: commercial
  href: https://artifacts.apis.io/lotsinvoice-com/plans/lotsinvoice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotsinvoice-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotsinvoice-com/rules/lotsinvoice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotsinvoice-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotsinvoice-com/json-ld/lotsinvoice-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotsinvoice-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotsinvoice-com/vocabulary/lotsinvoice-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotsinvoice-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lotsinvoice-com/data-model/lotsinvoice-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotsinvoice-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lotsinvoice-com/changelog/lotsinvoice-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotsinvoice-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lotsinvoice-com/conformance/lotsinvoice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotsinvoice-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotsinvoice-com/llms/lotsinvoice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotsinvoice-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotsinvoice-com/well-known/lotsinvoice-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsinvoice-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsinvoice-com/well-known/lotsinvoice-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsinvoice-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsinvoice-com/well-known/lotsinvoice-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsinvoice-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lotsinvoice-com/well-known/lotsinvoice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotsinvoice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotsinvoice-com/hosts/lotsinvoice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotsinvoice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotsinvoice-com/vendors/lotsinvoice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotsinvoice-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.lotsinvoice.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotsinvoice.com/changelog
- group: auth
  href: https://artifacts.apis.io/lotsinvoice-com/security/lotsinvoice-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotsinvoice-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotsinvoice-com/security/lotsinvoice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotsinvoice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotsinvoice.com/
- group: operate
  title: ''
  type: Support
  url: https://support.lotsinvoice.com/
- group: company
  title: ''
  type: Blog
  url: https://lotsinvoice.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lotsinvoice.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotstech.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://lotsinvoice.com/help
- group: operate
  title: ''
  type: Roadmap
  url: https://support.lotsinvoice.com/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://lotsinvoice.com/app
- group: docs
  title: ''
  type: APIReference
  url: https://api.lotsinvoice.com/docs.md
created: '2026-11-17'
description: LotsInvoice provides cloud‑based invoicing software tailored for small businesses and freelancers. Users can create unlimited invoices, estimates, and credit notes, customize branding with logos and colors, and integrate their own payment processors such as Stripe or Razorpay. The platform offers client portals, automated reminders, and real‑time payment tracking, all secured with encryption and nightly backups. Free signup credits are available, and pricing is per‑business with no hidden fees. Developers get a REST API described by a published OpenAPI 3.1 contract and an official remote MCP server with OAuth 2.1, both run by LotsTech.
image: https://lotsinvoice.com/opengraph-image?65369d389e2258e6
json_schemas:
- name: PatchApiV1LotsinvoiceBusinessesBusinessidMembersUseridReques
  property_count: 2
  slug: lotsinvoice-com-patch-api-v1-lotsinvoice-businesses-businessid-members-userid-reques
- name: PatchApiV1LotsinvoiceBusinessesBusinessidRecurringRecurringi
  property_count: 6
  slug: lotsinvoice-com-patch-api-v1-lotsinvoice-businesses-businessid-recurring-recurringi
- name: PostApiV1LotsinvoiceBusinessesBusinessidDocumentsDocumentidP
  property_count: 5
  slug: lotsinvoice-com-post-api-v1-lotsinvoice-businesses-businessid-documents-documentid-p
- name: PostApiV1LotsinvoiceBusinessesBusinessidImagesRequest
  property_count: 2
  slug: lotsinvoice-com-post-api-v1-lotsinvoice-businesses-businessid-images-request
- name: PostApiV1LotsinvoiceBusinessesBusinessidSupportAccessRequest
  property_count: 2
  slug: lotsinvoice-com-post-api-v1-lotsinvoice-businesses-businessid-support-access-request
- name: PostApiV1LotsinvoiceBusinessesBusinessidTemplatesCheckReques
  property_count: 2
  slug: lotsinvoice-com-post-api-v1-lotsinvoice-businesses-businessid-templates-check-reques
jsonld:
- class_count: 18
  name: Lotsinvoice Com Context
  property_count: 30
  slug: lotsinvoice-com-context
layout: provider
mcp_servers:
- description: Official remote MCP server for LotsInvoice (Streamable HTTP), listed in the official MCP Registry. Tools and REST endpoints are generated from the same registry per the provider docs.
  name: LotsInvoice MCP Server
  slug: lotsinvoice-mcp-server
modified: '2026-12-18'
name: LotsInvoice
nav: Providers
network: true
overview: 'LotsInvoice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Invoicing, Software-as-a-Service, Small Business, Freelancers, and Cloud.


  The LotsInvoice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsInvoice''s developer surface includes authentication, documentation, changelog, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: LotsInvoice Plans Pricing
  plan_count: 4
  slug: lotsinvoice-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: LotsInvoice API Rules
  rule_count: 69
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 3
  slug: lotsinvoice-com-rules
scopes:
- name: LotsInvoice Scopes
  scope_count: 6
  slug: lotsinvoice-com-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 15.1
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 47.3
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lotsinvoice-com/lotsinvoice-com-2026-12-08T225353.png
security:
- kind: authentication
  name: LotsInvoice Authentication
  slug: lotsinvoice-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsInvoice Domain Security
  slug: lotsinvoice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsInvoice Vulnerability Disclosure
  slug: lotsinvoice-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-invoice
  slug: lotsinvoice-com-lots-invoice
  url: https://artifacts.apis.io/lotsinvoice-com/skills/lotsinvoice-com-lots-invoice.md
slug: lotsinvoice-com
tags:
- Invoicing
- Software-as-a-Service
- Small Business
- Freelancers
- Cloud
website: https://lotsinvoice.com/
---

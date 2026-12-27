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
  - sandbox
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
    mcp_registry_listing: listed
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
  score: 18.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.ifthenpay.com
  baseurl_source: declared
  description: 'Ifthenpay API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Ifthenpay API
  slug: ifthenpay-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/ifthenpay-com/capabilities/ifthenpay-com-capability-edges.yml
  title: Ifthenpay Business Capability Map
  type: CapabilityMap
  url: capabilities/ifthenpay-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/ifthenpay-com/rules/ifthenpay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ifthenpay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ifthenpay-com/json-ld/ifthenpay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ifthenpay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ifthenpay-com/vocabulary/ifthenpay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ifthenpay-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ifthenpay-com/data-model/ifthenpay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ifthenpay-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/ifthenpay-com/sandbox/ifthenpay-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ifthenpay-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ifthenpay-com/authentication/ifthenpay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ifthenpay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ifthenpay-com/conformance/ifthenpay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ifthenpay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ifthenpay-com/llms/ifthenpay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifthenpay-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ifthenpay-com/mcp/ifthenpay-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ifthenpay-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ifthenpay-com/hosts/ifthenpay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifthenpay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ifthenpay-com/vendors/ifthenpay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ifthenpay-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ifthenpay.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ifthenpay.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://backoffice.ifthenpay.com/Account/Login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ifthenpay
- group: auth
  href: https://artifacts.apis.io/ifthenpay-com/security/ifthenpay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifthenpay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ifthenpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ifthenpay.com/docs/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://ifthenpay.com/?lang=en#pricing
- group: operate
  title: ''
  type: Support
  url: https://helpdesk.ifthenpay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ifthenpay.com/?lang=en#developers
coverage:
  checked: '2026-11-12'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after exhaustive probing.
  evidence:
  - status: 404
    url: https://api.ifthenpay.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Ifthenpay provides digital payment solutions for businesses, offering methods such as Multibanco Reference, MB WAY, PayShop, credit cards, Google Pay, Apple Pay, and Pix. The service has no monthly fees or membership costs and targets companies seeking easy integration of payment options. It emphasizes simplicity, security, and local payment methods popular in Portugal, aiming to streamline transactions for merchants and developers alike.
image: https://www.ifthenpay.com/images/seo/ifthenpay.jpg
json_schemas:
- name: GetGetpaymentsjsonv2Response
  property_count: 13
  slug: ifthenpay-com-get-getpaymentsjsonv2-response
- name: PostMultibancoReferenceInitRequest
  property_count: 11
  slug: ifthenpay-com-post-multibanco-reference-init-request
- name: PostMultibancoReferenceInitResponse
  property_count: 8
  slug: ifthenpay-com-post-multibanco-reference-init-response
- name: PostSpgPaymentMbwayRequest
  property_count: 7
  slug: ifthenpay-com-post-spg-payment-mbway-request
- name: PostV2PaymentsReadRequest
  property_count: 11
  slug: ifthenpay-com-post-v2-payments-read-request
- name: PostV2PaymentsReadResponse
  property_count: 3
  slug: ifthenpay-com-post-v2-payments-read-response
jsonld:
- class_count: 16
  name: Ifthenpay Com Context
  property_count: 59
  slug: ifthenpay-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at ai.ifthenpay.com.
  name: Ifthenpay MCP Server
  slug: ifthenpay-com-mcp-yml
modified: '2026-11-12'
name: Ifthenpay
nav: Providers
network: true
overview: 'Ifthenpay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, E-Commerce, Point-of-Sale, and Direct Debits.


  The Ifthenpay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ifthenpay''s developer surface includes sandbox, authentication, documentation, pricing, support, and 17 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Ifthenpay API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: ifthenpay-com-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ifthenpay-com/ifthenpay-com-2026-12-08T215922.png
security:
- kind: authentication
  name: Ifthenpay Authentication
  slug: ifthenpay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ifthenpay Domain Security
  slug: ifthenpay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ifthenpay-com
tags:
- Payments
- Fintech
- E-Commerce
- Point-of-Sale
- Direct Debits
- Payment Gateway
- Digital Banking
website: https://ifthenpay.com/
---

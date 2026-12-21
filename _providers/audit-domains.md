---
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: audit.domains Agentic Access
  operation_count: 10
  slug: audit-domains-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 4
apis:
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Key usage and allowance
  name: audit.domains Account API
  slug: audit-domains-account-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Deterministic valuations and comparable sales for one domain
  name: audit.domains Appraisals API
  slug: audit-domains-appraisals-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Multi-domain appraisal with reserve-then-settle metering
  name: audit.domains Bulk API
  slug: audit-domains-bulk-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Recorded domain sales search
  name: audit.domains Sales API
  slug: audit-domains-sales-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Domains API from audit.domains, for domains.
  name: audit.domains Domains API
  slug: audit-domains-domains-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Lists domains approaching expiry and domains that have recently expired, with cursor pagination, so buyers and agents can watch the drop market.
  name: audit.domains Expiring Domains API
  slug: audit-domains-expiring-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Cached Appraisal Aggregate API from audit.domains, for cached appraisal aggregate.
  name: audit.domains Cached Appraisal Aggregate API
  slug: audit-domains-cached-appraisal-aggregate-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Cached Appraisal Embed API from audit.domains, for cached appraisal embed.
  name: audit.domains Cached Appraisal Embed API
  slug: audit-domains-cached-appraisal-embed-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Certificate Verdict API from audit.domains, for certificate verdict.
  name: audit.domains Certificate Verdict API
  slug: audit-domains-certificate-verdict-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Comps Embed API from audit.domains, for comps embed.
  name: audit.domains Comps Embed API
  slug: audit-domains-comps-embed-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Comps Machine Translation API from audit.domains, for comps machine translation.
  name: audit.domains Comps Machine Translation API
  slug: audit-domains-comps-machine-translation-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Fresh Appraisal Aggregate API from audit.domains, for fresh appraisal aggregate.
  name: audit.domains Fresh Appraisal Aggregate API
  slug: audit-domains-fresh-appraisal-aggregate-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Fresh Appraisal Translation API from audit.domains, for fresh appraisal translation.
  name: audit.domains Fresh Appraisal Translation API
  slug: audit-domains-fresh-appraisal-translation-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Machine Inventory Aggregate API from audit.domains, for machine inventory aggregate.
  name: audit.domains Machine Inventory Aggregate API
  slug: audit-domains-machine-inventory-aggregate-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Preflight Vet API from audit.domains, for preflight vet.
  name: audit.domains Preflight Vet API
  slug: audit-domains-preflight-vet-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: The Purchase Readiness API from audit.domains, for purchase readiness.
  name: audit.domains Purchase Readiness API
  slug: audit-domains-purchase-readiness-api
- baseURL: https://audit.domains
  baseurl_source: declared
  conformant_ops: 0
  description: The machine API from audit.domains, for machine.
  name: audit.domains Machine API
  slug: audit-domains-machine-api
artifact_total: 36
common:
- group: design
  href: https://artifacts.apis.io/audit-domains/conventions/audit-domains-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/audit-domains-conventions.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/conventions/audit-domains-conventions.yml
  title: ''
  type: Conventions
  url: conventions/audit-domains-conventions.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/capabilities/audit-domains-capability-edges.yml
  title: audit.domains Business Capability Map
  type: CapabilityMap
  url: capabilities/audit-domains-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/audit-domains/plans/audit-domains-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audit-domains-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/audit-domains/integrations/audit-domains-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/audit-domains-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/audit-domains/agentic-access/audit-domains-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audit-domains-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/rules/audit-domains-rules.yml
  title: ''
  type: Spectral
  url: rules/audit-domains-rules.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/json-ld/audit-domains-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audit-domains-context.jsonld
- group: design
  href: https://artifacts.apis.io/audit-domains/vocabulary/audit-domains-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audit-domains-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/audit-domains/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/data-model/audit-domains-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audit-domains-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://audit.domains/terms
- group: auth
  href: https://artifacts.apis.io/audit-domains/authentication/audit-domains-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audit-domains-authentication.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/errors/audit-domains-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audit-domains-problem-types.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/conformance/audit-domains-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audit-domains-conformance.yml
- group: agent
  href: https://artifacts.apis.io/audit-domains/llms/audit-domains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audit-domains-llms.txt
- group: other
  href: https://artifacts.apis.io/audit-domains/a2a/audit-domains-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/audit-domains-a2a.yml
- group: build
  href: https://artifacts.apis.io/audit-domains/mcp/audit-domains-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/audit-domains-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/audit-domains/mcp/audit-domains-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/audit-domains-mcp.yml
- group: auth
  href: https://artifacts.apis.io/audit-domains/well-known/audit-domains-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audit-domains-security.txt
- group: agent
  href: https://artifacts.apis.io/audit-domains/well-known/audit-domains-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audit-domains-well-known.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/hosts/audit-domains-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audit-domains-hosts.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/vendors/audit-domains-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audit-domains-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://audit.domains/status
- group: company
  title: ''
  type: Blog
  url: https://audit.domains/blog/how-to-value-a-domain-name/
- group: auth
  href: https://artifacts.apis.io/audit-domains/security/audit-domains-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/audit-domains-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/audit-domains/security/audit-domains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audit-domains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audit.domains/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://audit.domains/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://audit.domains/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://audit.domains/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://audit.domains/developers/
- group: operate
  title: ''
  type: Support
  url: https://audit.domains/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://audit.domains/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://audit.domains/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audit.domains/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audit.domains/privacy/
- group: commercial
  href: https://artifacts.apis.io/audit-domains/terms/audit-domains-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audit-domains-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/privacy/audit-domains-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audit-domains-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/eligibility/audit-domains-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audit-domains-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/audit-domains/ai-preferences/audit-domains-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/audit-domains-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/audit-domains/data-license/audit-domains-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audit-domains-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://audit.domains/.well-known/agent-skills/index.json
created: '2026-11-02'
description: audit.domains provides professional domain valuation and portfolio intelligence services. It offers sales-calibrated appraisals, bulk and batch appraisal, comparable sales, expiring-domain feeds, portfolio audit and a certified accuracy model backed by a public methodology. Its public API is published as OpenAPI 3.1 at /api/openapi.json and /.well-known/openapi.json; paid writes such as appraise and batch-appraisal accept an Idempotency-Key header, and every operation documents its retry safety in an x-idempotency note.
image: https://audit.domains/og-image.png
json_schemas:
- name: AgentPurchase
  property_count: 7
  slug: audit-domains-agent-purchase
- name: AgentPurchaseStatus
  property_count: 3
  slug: audit-domains-agent-purchase-status
- name: AgentStatus
  property_count: 2
  slug: audit-domains-agent-status
- name: Appraisal
  property_count: 14
  slug: audit-domains-appraisal
- name: CardAgentPay
  property_count: 8
  slug: audit-domains-card-agent-pay
- name: CardCheckout
  property_count: 4
  slug: audit-domains-card-checkout
- name: Comp
  property_count: 6
  slug: audit-domains-comp
- name: ExpiringPage
  property_count: 6
  slug: audit-domains-expiring-page
- name: Resolve
  property_count: 3
  slug: audit-domains-resolve
- name: SaleRecord
  property_count: 7
  slug: audit-domains-sale-record
jsonld:
- class_count: 17
  name: Audit Domains Context
  property_count: 74
  slug: audit-domains-context
layout: provider
mcp_servers:
- description: Remote MCP server at audit.domains.
  name: audit.domains MCP Server
  slug: audit-domains-mcp-yml
modified: '2026-12-06'
name: audit.domains
nav: Providers
network: true
overview: 'audit.domains publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Appraisals API, Bulk API, and 14 more. Tagged areas include Domain, Valuation, Analytics, Portfolio, and Domain Appraisal.


  The audit.domains catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  audit.domains'' developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, support, pricing, and 36 more developer resources.'
plans:
- name: audit.domains Plans Pricing
  plan_count: 3
  slug: audit-domains-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: audit.domains API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 4
  slug: audit-domains-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.09
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 62.1
    discoverability: 96.7
    operational_transparency: 23.8
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 5.9
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/audit-domains/audit-domains-2026-12-08T193246.png
security:
- kind: authentication
  name: audit.domains Authentication
  slug: audit-domains-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: audit.domains Domain Security
  slug: audit-domains-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: audit.domains Vulnerability Disclosure
  slug: audit-domains-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: appraise-domain
  slug: audit-domains-appraise
slug: audit-domains
tags:
- Domain
- Valuation
- Analytics
- Portfolio
- Domain Appraisal
- Marketplace
- Valuation Tools
- Verifiable Certificates
website: https://audit.domains/
---

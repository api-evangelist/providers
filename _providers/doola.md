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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Doola Agentic Access
  operation_count: 43
  slug: doola-agentic-access
  summary_line: 43 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: 'File a company''s annual report with its state: what to collect, what it costs, submission, confirmation and status.'
  name: Doola Annual Report Filing API
  slug: doola-annual-report-filing-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: Create or import companies for your customers, then track formation status.
  name: Doola Companies API
  slug: doola-companies-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: Track a company's compliance obligations and their due dates.
  name: Doola Compliance API
  slug: doola-compliance-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: Mint the token the doola SDK uses in your customer's browser.
  name: Doola Customer sessions API
  slug: doola-customer-sessions-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: Create and look up customers under your partner tenant.
  name: Doola Customers API
  slug: doola-customers-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: List, download and upload a company's formation documents.
  name: Doola Documents API
  slug: doola-documents-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: 'Apply for an ITIN for a company''s members: price, eligibility, the draft request and its status.'
  name: Doola ITIN API
  slug: doola-itin-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: Sandbox-only helpers to drive a test company through the Formation and EinCreation milestones end to end.
  name: Doola Playground (sandbox only) API
  slug: doola-playground-sandbox-only-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: 'Static lookups for building company-creation requests: NAICS codes, states, countries, and state filing fees.'
  name: Doola Reference data API
  slug: doola-reference-data-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: Actions doola needs you to take on a company, such as supplying new name options after a state rejection.
  name: Doola Required Actions API
  slug: doola-required-actions-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: Keys for the doola Embedded SDK.
  name: Doola SDK API
  slug: doola-sdk-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: Request embedded signing sessions for pending company documents.
  name: Doola Signatures API
  slug: doola-signatures-api
- baseURL: https://api.test.doola.com
  baseurl_source: declared
  description: 'Track and confirm a company''s federal tax filing for each tax year: where the return stands, when it is due and whether the filing window is open.'
  name: Doola Tax Filing API
  slug: doola-tax-filing-api
artifact_total: 32
asyncapis:
- description: ''
  name: Doola Webhooks
  slug: doola-webhooks
common:
- group: other
  href: https://artifacts.apis.io/doola/capabilities/doola-capability-edges.yml
  title: Doola Business Capability Map
  type: CapabilityMap
  url: capabilities/doola-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doola/agentic-access/doola-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doola-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/doola/plans/doola-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doola-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/doola/rules/doola-rules.yml
  title: ''
  type: Spectral
  url: rules/doola-rules.yml
- group: design
  href: https://artifacts.apis.io/doola/json-ld/doola-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doola-context.jsonld
- group: design
  href: https://artifacts.apis.io/doola/vocabulary/doola-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doola-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doola/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doola/asyncapi/doola-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/doola-webhooks.yml
- group: design
  href: https://artifacts.apis.io/doola/data-model/doola-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doola-data-model.yml
- group: operate
  href: https://artifacts.apis.io/doola/changelog/doola-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/doola-changelog.yml
- group: design
  href: https://artifacts.apis.io/doola/conventions/doola-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/doola-conventions.yml
- group: design
  href: https://artifacts.apis.io/doola/conventions/doola-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doola-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.oneleet.com/doola?tab=vulnerabilityDisclosure
- group: auth
  href: https://artifacts.apis.io/doola/authentication/doola-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doola-authentication.yml
- group: design
  href: https://artifacts.apis.io/doola/errors/doola-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doola-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doola/conformance/doola-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doola-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doola/llms/doola-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doola-llms.txt
- group: other
  href: https://artifacts.apis.io/doola/a2a/doola-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/doola-a2a.yml
- group: agent
  href: https://artifacts.apis.io/doola/mcp/doola-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doola-mcp.yml
- group: auth
  href: https://artifacts.apis.io/doola/well-known/doola-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doola-security.txt
- group: auth
  href: https://artifacts.apis.io/doola/well-known/doola-partners-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doola-partners-portal-security.txt
- group: auth
  href: https://artifacts.apis.io/doola/well-known/doola-doola-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doola-doola-security.txt
- group: auth
  href: https://artifacts.apis.io/doola/well-known/doola-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doola-app-security.txt
- group: agent
  href: https://artifacts.apis.io/doola/well-known/doola-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doola-well-known.yml
- group: other
  href: https://artifacts.apis.io/doola/hosts/doola-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doola-hosts.yml
- group: other
  href: https://artifacts.apis.io/doola/vendors/doola-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doola-vendors.yml
- group: build
  href: https://artifacts.apis.io/doola/packages/doola-packages.yml
  title: ''
  type: SDKs
  url: packages/doola-packages.yml
- group: build
  href: https://artifacts.apis.io/doola/packages/doola-packages.yml
  title: ''
  type: Packages
  url: packages/doola-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doola.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.doola.com/blog/register-a-business-in-wyoming/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.doola.com/api/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.doola.com/sdk/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.test.doola.com`
- group: auth
  href: https://artifacts.apis.io/doola/security/doola-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doola-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doola/security/doola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doola-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.doola.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.doola.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.doola.com/formation-api/
- group: company
  title: ''
  type: Blog
  url: https://www.doola.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.doola.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doola.com/privacy-policy/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.doola.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.doola.com/.well-known/skills/index.json
created: '2026-11-30'
description: Doola provides a platform that helps international founders start and run US businesses easily. It offers LLC and C‑Corp formation, tax filing, bookkeeping, analytics, and an AI co‑founder that answers business questions. The service includes a Formation API, pricing plans starting at $297/year, and integrates with partners like Mercury for banking. Doola aims to democratize access to US business formation for founders worldwide, supporting over 32,000 founders across 175+ countries.
image: https://www.doola.com/wp-content/uploads/2025/04/doola-is-for-dooers.png
json_schemas:
- name: CreateCompanyRequest
  property_count: 13
  slug: doola-create-company-request
- name: ImportCompanyRequest
  property_count: 17
  slug: doola-import-company-request
- name: PartnerAnnualReportFilingResponse
  property_count: 12
  slug: doola-partner-annual-report-filing-response
- name: PartnerCompanyResponse
  property_count: 28
  slug: doola-partner-company-response
- name: PartnerRequiredActionDto
  property_count: 14
  slug: doola-partner-required-action-dto
- name: PartnerTaxFilingYearDto
  property_count: 16
  slug: doola-partner-tax-filing-year-dto
jsonld:
- class_count: 81
  name: Doola Context
  property_count: 168
  slug: doola-context
layout: provider
mcp_servers:
- description: Remote MCP server at ask.doola.com.
  name: Doola MCP Server
  slug: doola-mcp-yml
modified: '2026-11-30'
name: Doola
nav: Providers
network: true
overview: 'Doola publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Annual Report Filing API, Companies API, Compliance API, and 10 more. Tagged areas include Formation, Tax, Bookkeeping, Analytics, and AI Co‑founder.


  The Doola catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Doola''s developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, API reference, engineering blog, and 36 more developer resources.'
plans:
- name: Doola Plans Pricing
  plan_count: 4
  slug: doola-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Doola API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 9
  slug: doola-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 56.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.98
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Doola Authentication
  slug: doola-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Doola Domain Security
  slug: doola-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Doola Vulnerability Disclosure
  slug: doola-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: doola-create-company-with-services
  slug: doola-create-company-with-services
  url: https://artifacts.apis.io/doola/skills/doola-create-company-with-services.md
- name: doola-create-customer
  slug: doola-create-customer
  url: https://artifacts.apis.io/doola/skills/doola-create-customer.md
- name: doola-itin-apply
  slug: doola-itin-apply
  url: https://artifacts.apis.io/doola/skills/doola-itin-apply.md
- name: doola-resolve-required-action
  slug: doola-resolve-required-action
  url: https://artifacts.apis.io/doola/skills/doola-resolve-required-action.md
slug: doola
tags:
- Formation
- Tax
- Bookkeeping
- Analytics
- AI Co‑founder
- Compliance
- Business Services
- US Business
website: https://www.doola.com
---

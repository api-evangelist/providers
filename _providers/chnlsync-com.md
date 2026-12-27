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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: CHNLSYNC Agentic Access
  operation_count: 75
  slug: chnlsync-com-agentic-access
  summary_line: 75 operations · 44 acting
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server com.chnlsync/advisor (registry version 0.2.0) for FCC copper retirement lookups and a broker-reviewed IT advisor; tools/list returned check_copper_retirement, ask_syn
  name: Sync by CHNLSYNC MCP Server
  slug: sync-advisor-mcp
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The copper-retirement API from CHNLSYNC — 1 operation(s) for copper-retirement.
  name: CHNLSYNC Copper Retirement API
  slug: chnlsync-com-copper-retirement-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  description: The customer-agent API from CHNLSYNC — 4 operation(s) for customer-agent.
  name: CHNLSYNC Customer Agent API
  slug: chnlsync-com-customer-agent-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  description: The customer API from CHNLSYNC — 32 operation(s) for customer.
  name: CHNLSYNC Customer API
  slug: chnlsync-com-customer-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  description: The customer-bills API from CHNLSYNC — 7 operation(s) for customer-bills.
  name: CHNLSYNC Customer Bills API
  slug: chnlsync-com-customer-bills-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  description: The customer-decisions API from CHNLSYNC — 2 operation(s) for customer-decisions.
  name: CHNLSYNC Customer Decisions API
  slug: chnlsync-com-customer-decisions-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  description: The customer-helpdesk API from CHNLSYNC — 5 operation(s) for customer-helpdesk.
  name: CHNLSYNC Customer Helpdesk API
  slug: chnlsync-com-customer-helpdesk-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The customer-intake API from CHNLSYNC — 4 operation(s) for customer-intake.
  name: CHNLSYNC Customer Intake API
  slug: chnlsync-com-customer-intake-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  description: The customer-inventory API from CHNLSYNC — 8 operation(s) for customer-inventory.
  name: CHNLSYNC Customer Inventory API
  slug: chnlsync-com-customer-inventory-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  description: The customer-outcomes API from CHNLSYNC — 1 operation(s) for customer-outcomes.
  name: CHNLSYNC Customer Outcomes API
  slug: chnlsync-com-customer-outcomes-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Healthz API from CHNLSYNC — 1 operation(s) for healthz.
  name: CHNLSYNC Healthz API
  slug: chnlsync-com-healthz-api
- baseURL: https://api.chnlsync.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Inngest API from CHNLSYNC — 1 operation(s) for inngest.
  name: CHNLSYNC Inngest API
  slug: chnlsync-com-inngest-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/chnlsync-com/capabilities/chnlsync-com-capability-edges.yml
  title: CHNLSYNC Business Capability Map
  type: CapabilityMap
  url: capabilities/chnlsync-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chnlsync-com/agentic-access/chnlsync-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chnlsync-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/chnlsync-com/plans/chnlsync-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chnlsync-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chnlsync-com/rules/chnlsync-com-rules.yml
  title: ''
  type: Spectral
  url: rules/chnlsync-com-rules.yml
- group: design
  href: https://artifacts.apis.io/chnlsync-com/json-ld/chnlsync-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chnlsync-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/chnlsync-com/vocabulary/chnlsync-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chnlsync-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chnlsync-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chnlsync-com/data-model/chnlsync-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chnlsync-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/chnlsync-com/components/chnlsync-com-components.yml
  title: ''
  type: Components
  url: components/chnlsync-com-components.yml
- group: operate
  href: https://artifacts.apis.io/chnlsync-com/changelog/chnlsync-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chnlsync-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/chnlsync-com/conventions/chnlsync-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chnlsync-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/chnlsync-com/lifecycle/chnlsync-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chnlsync-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chnlsync-com/errors/chnlsync-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chnlsync-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chnlsync-com/conformance/chnlsync-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chnlsync-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/chnlsync-com/overlays/chnlsync-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chnlsync-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chnlsync-com/llms/chnlsync-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chnlsync-com-llms.txt
- group: build
  href: https://artifacts.apis.io/chnlsync-com/mcp/chnlsync-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chnlsync-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/chnlsync-com/well-known/chnlsync-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chnlsync-com-security.txt
- group: agent
  href: https://artifacts.apis.io/chnlsync-com/well-known/chnlsync-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chnlsync-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chnlsync-com/hosts/chnlsync-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chnlsync-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/chnlsync-com/integrations/chnlsync-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chnlsync-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chnlsync-com/vendors/chnlsync-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chnlsync-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://chnlsync.com/solutions/security
- group: auth
  href: https://artifacts.apis.io/chnlsync-com/authentication/chnlsync-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chnlsync-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chnlsync-com/security/chnlsync-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chnlsync-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chnlsync-com/security/chnlsync-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chnlsync-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chnlsync.com/
- group: docs
  title: ''
  type: Documentation
  url: https://chnlsync.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://chnlsync.com/start
- group: company
  title: ''
  type: About
  url: https://chnlsync.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chnlsync.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chnlsync.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chnlsync
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chnlsync.com/llms.txt
- group: other
  title: ''
  type: Sitemap
  url: https://chnlsync.com/sitemap.xml
- group: operate
  title: ''
  type: Support
  url: mailto:will@chnlsync.com
- group: commercial
  href: https://artifacts.apis.io/chnlsync-com/terms/chnlsync-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chnlsync-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chnlsync-com/privacy/chnlsync-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chnlsync-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chnlsync-com/eligibility/chnlsync-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chnlsync-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chnlsync-com/data-license/chnlsync-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chnlsync-com-data-license.yml
created: '2026-11-03'
description: CHNLSYNC ("The AI-Native Technology Brokerage", tagline "Advise. Source. Manage.") is a technology brokerage for businesses with 20-500 employees. Buyers describe what is not working - phone systems at end of life, copper line retirement notices, contract renewals, overpriced circuits - and CHNLSYNC builds a case file, researches a network of 300+ suppliers and recommends a path across connectivity, UCaaS, CCaaS, CPaaS, security, SASE, cloud, colocation and CX/voice AI, with a named human broker (founder Will Kennedy) reviewing every introduction. It uses a supplier-paid model with no buyer advisory fee, and publishes a Copper Retirement Tracker with an embeddable widget and JSON feed.
image: https://chnlsync.com/assets/og-image.png
json_schemas:
- name: AgentCallbackRequest
  property_count: 2
  slug: chnlsync-com-agent-callback-request
- name: AgentCallbackResponse
  property_count: 3
  slug: chnlsync-com-agent-callback-response
- name: AgentChatResponse
  property_count: 6
  slug: chnlsync-com-agent-chat-response
- name: AgentSessionCreateRequest
  property_count: 6
  slug: chnlsync-com-agent-session-create-request
- name: AgentSessionCreateResponse
  property_count: 7
  slug: chnlsync-com-agent-session-create-response
- name: BillRead
  property_count: 18
  slug: chnlsync-com-bill-read
- name: CopperRetirementResponse
  property_count: 6
  slug: chnlsync-com-copper-retirement-response
- name: CustomerChatResponse
  property_count: 15
  slug: chnlsync-com-customer-chat-response
- name: DecisionMutation
  property_count: 24
  slug: chnlsync-com-decision-mutation
- name: RatingInput
  property_count: 3
  slug: chnlsync-com-rating-input
- name: RatingResult
  property_count: 1
  slug: chnlsync-com-rating-result
- name: ServiceLineInput
  property_count: 15
  slug: chnlsync-com-service-line-input
- name: ServiceLineUpdate
  property_count: 14
  slug: chnlsync-com-service-line-update
- name: TicketRead
  property_count: 18
  slug: chnlsync-com-ticket-read
jsonld:
- class_count: 120
  name: Chnlsync Com Context
  property_count: 354
  slug: chnlsync-com-context
layout: provider
mcp_servers:
- description: ''
  name: CHNLSYNC MCP Server
  slug: mcp
modified: '2026-11-03'
name: CHNLSYNC
nav: Providers
network: true
overview: 'CHNLSYNC publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Copper Retirement API, Customer Agent API, Customer API, and 9 more. Tagged areas include Company, Technology Brokerage, Telecommunications, Connectivity, and UCaaS.


  The CHNLSYNC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CHNLSYNC''s developer surface includes changelog, authentication, documentation, getting-started guide, support, and 35 more developer resources.'
plans:
- name: CHNLSYNC Plans Pricing
  plan_count: 1
  slug: chnlsync-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: CHNLSYNC Rate Limits
  slug: chnlsync-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: CHNLSYNC API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 11
  slug: chnlsync-com-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.4
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 35
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/chnlsync-com/chnlsync-com-2026-12-08T195950.png
security:
- kind: authentication
  name: CHNLSYNC Authentication
  slug: chnlsync-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CHNLSYNC Domain Security
  slug: chnlsync-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CHNLSYNC Vulnerability Disclosure
  slug: chnlsync-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: check-copper-retirement
  slug: chnlsync-com-check-copper-retirement
  url: https://artifacts.apis.io/chnlsync-com/skills/chnlsync-com-check-copper-retirement.md
- name: consult-advisor
  slug: chnlsync-com-consult-advisor
  url: https://artifacts.apis.io/chnlsync-com/skills/chnlsync-com-consult-advisor.md
slug: chnlsync-com
tags:
- Company
- Technology Brokerage
- Telecommunications
- Connectivity
- UCaaS
- CCaaS
- Cloud
- Copper Retirement
- Artificial Intelligence
website: https://chnlsync.com/
---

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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 4
  name: TSG Global Agentic Access
  operation_count: 145
  slug: tsgglobal-agentic-access
  summary_line: 145 operations · 97 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: The GraphQL API behind the Customer Portal, used for number search and ordering, CDR reports and compliance orders such as toll-free verification and short-code submissions. Callers send a Bearer toke
  name: TSG Global GraphQL API
  slug: tsgglobal-graphql-api
- description: TSG Global's TNID caller-identity API, exposed as two GraphQL servers (company and user). It covers identity, connections, subscriptions, 10DLC brands and campaigns, and webhooks. The docs list stagin
  name: TNID API
  slug: tnid-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Administration API from TSG Global, for administration.
  name: TSG Global Administration API
  slug: tsgglobal-administration-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Brands API from TSG Global, for brands.
  name: TSG Global Brands API
  slug: tsgglobal-brands-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Business applications API from TSG Global, for business applications.
  name: TSG Global Business applications API
  slug: tsgglobal-business-applications-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Business questions API from TSG Global, for business questions.
  name: TSG Global Business questions API
  slug: tsgglobal-business-questions-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Campaigns API from TSG Global, for campaigns.
  name: TSG Global Campaigns API
  slug: tsgglobal-campaigns-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Getting started API from TSG Global, for getting started.
  name: TSG Global Getting started API
  slug: tsgglobal-getting-started-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Guided intake API from TSG Global, for guided intake.
  name: TSG Global Guided intake API
  slug: tsgglobal-guided-intake-api
- baseURL: https://sms.tsgglobal.world
  baseurl_source: declared
  description: Send MMS. Host mmsc.tsgglobal.world.
  name: TSG Global MMS API
  slug: tsgglobal-mms-api
- baseURL: https://sms.tsgglobal.world
  baseurl_source: declared
  description: Reusable MMS templates with {placeholder} substitution. Host mmsc.tsgglobal.world.
  name: TSG Global MMS templates API
  slug: tsgglobal-mms-templates-api
- baseURL: https://sms.tsgglobal.world
  baseurl_source: declared
  description: Per-number SMS, MMS and voice settings. Host api-service.tsgglobal.world.
  name: TSG Global Number configuration API
  slug: tsgglobal-number-configuration-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Number pools API from TSG Global, for number pools.
  name: TSG Global Number pools API
  slug: tsgglobal-number-pools-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Partner assessment API from TSG Global, for partner assessment.
  name: TSG Global Partner assessment API
  slug: tsgglobal-partner-assessment-api
- baseURL: https://10dlc-campaigns.com/api/v1
  baseurl_source: declared
  description: The Registrations API from TSG Global, for registrations.
  name: TSG Global Registrations API
  slug: tsgglobal-registrations-api
- baseURL: https://sms.tsgglobal.world
  baseurl_source: declared
  description: Send SMS and fetch messages. Host sms.tsgglobal.world.
  name: TSG Global SMS API
  slug: tsgglobal-sms-api
artifact_total: 40
common:
- group: agent
  href: https://artifacts.apis.io/tsgglobal/agentic-access/tsgglobal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tsgglobal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tsgglobal/rules/tsgglobal-rules.yml
  title: ''
  type: Spectral
  url: rules/tsgglobal-rules.yml
- group: design
  href: https://artifacts.apis.io/tsgglobal/json-ld/tsgglobal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tsgglobal-context.jsonld
- group: design
  href: https://artifacts.apis.io/tsgglobal/vocabulary/tsgglobal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tsgglobal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tsgglobal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tsgglobal/data-model/tsgglobal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tsgglobal-data-model.yml
- group: design
  href: https://artifacts.apis.io/tsgglobal/conventions/tsgglobal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tsgglobal-conventions.yml
- group: design
  href: https://artifacts.apis.io/tsgglobal/conventions/tsgglobal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tsgglobal-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tsgglobal/authentication/tsgglobal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tsgglobal-authentication.yml
- group: design
  href: https://artifacts.apis.io/tsgglobal/errors/tsgglobal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tsgglobal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tsgglobal/conformance/tsgglobal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tsgglobal-conformance.yml
- group: other
  href: https://artifacts.apis.io/tsgglobal/overlays/tsgglobal-campaign-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tsgglobal-campaign-manager-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tsgglobal/llms/tsgglobal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tsgglobal-llms.txt
- group: build
  href: https://artifacts.apis.io/tsgglobal/mcp/tsgglobal-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tsgglobal-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tsgglobal/mcp/tsgglobal-docs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tsgglobal-docs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tsgglobal/well-known/tsgglobal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tsgglobal-well-known.yml
- group: other
  href: https://artifacts.apis.io/tsgglobal/hosts/tsgglobal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tsgglobal-hosts.yml
- group: other
  href: https://artifacts.apis.io/tsgglobal/vendors/tsgglobal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tsgglobal-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tsgglobal/security/tsgglobal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tsgglobal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tsgglobal/security/tsgglobal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tsgglobal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tsgglobal/security/tsgglobal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsgglobal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tsgglobal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.tsgglobal.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://support.tsgglobal.com/docs/api-quick-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://support.tsgglobal.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.tsgglobal.com/docs/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.tsgglobal.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tsgglobal.com/
- group: start
  title: ''
  type: Login
  url: https://customer-portal.tsgglobal.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tsgglobal.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.tsgglobal.com/insights/
- group: auth
  title: ''
  type: Security
  url: https://www.tsgglobal.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.tsgglobal.com/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tsgglobal.com/legal/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tsgglobal.com/legal/#privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.tsgglobal.com/contact/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tsgglobal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.tsgglobal.com/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/tsgglobal
created: '2026-12-24'
description: TSG Global is a licensed communications carrier, in business since 2007, that offers carrier-direct SMS, MMS and voice. It sells phone numbers (including toll-free), TNID caller identity, wholesale routing, and 10DLC and messaging compliance that its own staff run for customers. Developers use REST and GraphQL APIs to send and receive SMS and MMS, manage MMS templates and delivery receipts, search for, order and configure numbers, and submit short-code and toll-free verification orders. SMPP and SMTP access is also offered, and the docs publish an OpenAPI specification, a changelog, a staging environment and MCP guidance for AI assistants.
image: https://www.tsgglobal.com/og-card.png
json_schemas:
- name: BrandFull
  property_count: 35
  slug: tsgglobal-brand-full
- name: CampaignCreate
  property_count: 27
  slug: tsgglobal-campaign-create
- name: CampaignFull
  property_count: 43
  slug: tsgglobal-campaign-full
- name: MmsForwardRequest
  property_count: 1
  slug: tsgglobal-mms-forward-request
- name: MmsForwardResponse
  property_count: 1
  slug: tsgglobal-mms-forward-response
- name: NumberConfiguration
  property_count: 15
  slug: tsgglobal-number-configuration
- name: RegistrationCreate
  property_count: 0
  slug: tsgglobal-registration-create
- name: RegistrationPatch
  property_count: 3
  slug: tsgglobal-registration-patch
- name: Registration
  property_count: 14
  slug: tsgglobal-registration
- name: SendSmsRequest
  property_count: 8
  slug: tsgglobal-send-sms-request
- name: SmsEnablementRequest
  property_count: 12
  slug: tsgglobal-sms-enablement-request
- name: SmsMessage
  property_count: 18
  slug: tsgglobal-sms-message
jsonld:
- class_count: 39
  name: Tsgglobal Context
  property_count: 194
  slug: tsgglobal-context
layout: provider
mcp_servers:
- description: 'Public, read-only documentation MCP server: searches and reads the TSG Global developer docs. Cannot call any TSG Global API or read account data.'
  name: TSG Global API Documentation MCP server
  slug: tsg-global-api-documentation
modified: '2026-12-24'
name: TSG Global
nav: Providers
network: true
overview: 'TSG Global publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Administration API, Brands API, Business applications API, and 13 more. Tagged areas include Company, Telecommunications, SMS, MMS, and Voice.


  The TSG Global catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TSG Global''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, support, pricing, and 32 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: TSG Global API Rules
  rule_count: 58
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 13
  slug: tsgglobal-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 20.4
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 28.6
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TSG Global Authentication
  slug: tsgglobal-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TSG Global Domain Security
  slug: tsgglobal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TSG Global Vulnerability Disclosure
  slug: tsgglobal-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: TSG Global Trust Center
  slug: tsgglobal-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: tsgglobal-import-and-retrieve-business-application
  slug: tsgglobal-import-and-retrieve-business-application
  url: https://artifacts.apis.io/tsgglobal/skills/tsgglobal-import-and-retrieve-business-application.md
- name: tsgglobal-mms-template-workflow
  slug: tsgglobal-mms-template-workflow
  url: https://artifacts.apis.io/tsgglobal/skills/tsgglobal-mms-template-workflow.md
- name: tsgglobal-number-pool-request-creation
  slug: tsgglobal-number-pool-request-creation
  url: https://artifacts.apis.io/tsgglobal/skills/tsgglobal-number-pool-request-creation.md
- name: tsgglobal-send-and-retrieve-sms
  slug: tsgglobal-send-and-retrieve-sms
  url: https://artifacts.apis.io/tsgglobal/skills/tsgglobal-send-and-retrieve-sms.md
slug: tsgglobal
tags:
- Company
- Telecommunications
- SMS
- MMS
- Voice
- Phone Numbers
- 10DLC
- Messaging Compliance
- CPaaS
website: https://www.tsgglobal.com/
---

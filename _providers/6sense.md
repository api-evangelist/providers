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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: 6sense Agentic Access
  operation_count: 16
  slug: 6sense-agentic-access
  summary_line: 16 operations · 5 acting
api_count: 7
apis:
- baseURL: https://epsilon.6sense.com
  baseurl_source: declared
  description: The Company API from 6sense — 1 operation(s) for company.
  name: 6sense Company API
  phrasing_intents:
  - id: getCompanyDetails
    intent: Identify a company from a visitor IP address
    question: Which company is behind the IP address visiting my website?
  - id: getProductsList
    intent: List the products on my company API account
    question: Which products are enabled for my company API account?
  - id: getAccountsList
    intent: List the accounts in a segment (company/v1 route)
    question: How can I pull every account that belongs to one of my segments through the /company/v1/segment route?
  - id: getSegments
    intent: List my segments (company/v1 route)
    question: What segments do I have when I call the /company/v1/segments route?
  - id: getAccountsList_1
    intent: List the accounts in a segment (v1/company route)
    question: How do I get the accounts in a segment through the /v1/company/segment route?
  - id: getSegments_1
    intent: List my segments (v1/company route)
    question: What segments come back from the /v1/company/segments route?
  - id: validateSegment
    intent: Check that my token can access segments
    question: Does my API token actually have access to segments?
  phrasing_ops: 7
  slug: 6sense-company-api
- baseURL: https://api.6sense.com
  baseurl_source: declared
  description: The Enrichment API from 6sense — 2 operation(s) for enrichment.
  name: 6sense Enrichment API
  phrasing_intents:
  - id: enrichPeople
    intent: Batch enrich contact records
    question: How do I enrich a batch of contacts with 6sense data?
  - id: companyFirmographics
    intent: Enrich a company with firmographics
    question: Which firmographic details can I add to a company record?
  phrasing_ops: 2
  slug: 6sense-enrichment-api
- baseURL: https://api.6sense.com
  baseurl_source: declared
  description: The People API from 6sense — 4 operation(s) for people.
  name: 6sense People API
  phrasing_intents:
  - id: searchPeople
    intent: Search for contacts at a company
    question: How do I find contacts who work at a specific company domain?
  - id: getSearchDictionary
    intent: Get the valid people search filter values
    question: What job levels and job functions are valid filters in a people search?
  - id: getEnrichment
    intent: Enrich people records without scoring
    question: How do I enrich people records without also scoring them?
  - id: getScore
    intent: Score people records without enrichment
    question: How do I get just a score for my contacts without enrichment data?
  - id: getScoreAndEnrichment
    intent: Score and enrich people records together
    question: Can I get both scores and enrichment for my contacts in one call?
  - id: scoreV2
    intent: Submit people records to the base v2 people endpoint
    question: What happens when I post contacts to the base v2 people endpoint?
  phrasing_ops: 6
  slug: 6sense-people-api
- description: Hosted remote Model Context Protocol server at https://api.6sense.com/mcp (beta). Read-only retrieval of Revvy AI-powered 6sense insights — account insights, 6QA trends, keyword performance, ad campai
  name: 6sense MCP Server
  slug: 6sense-mcp
- baseURL: https://epsilon.6sense.com
  baseurl_source: declared
  description: The Scoring API from 6sense — 1 operation(s) for scoring.
  name: 6sense Scoring API
  phrasing_intents:
  - id: score
    intent: Score people records
    question: How do I get a score for the people in my database?
  phrasing_ops: 1
  slug: 6sense-scoring-api
artifact_total: 34
asyncapis:
- description: 'Outbound webhook events emitted by the 6sense AI Email product (formerly Conversational Email, formerly Saleswhale) to a customer-configured Target URL. PROVENANCE: 6sense does not publish an AsyncAPI'
  name: 6sense AI Email Webhooks
  slug: 6sense-ai-email-asyncapi
- description: ''
  name: 6Sense Ai Email Webhooks
  slug: 6sense-ai-email-webhooks
collections:
- collection_type: open
  name: 6sense Firmographics Company API
  slug: open-6sense-company-api
- collection_type: open
  name: 6sense Company Firmographics API
  slug: open-6sense-company-firmographics-api
- collection_type: open
  name: 6sense Company Identification API
  slug: open-6sense-company-identification-api
- collection_type: open
  name: 6sense Firmographics Company Enrichment API
  slug: open-6sense-enrichment-api
- collection_type: open
  name: 6sense Lead Scoring API
  slug: open-6sense-lead-scoring-api
- collection_type: open
  name: 6sense Lead Scoring And Firmographics API
  slug: open-6sense-lead-scoring-firmographics-api
- collection_type: open
  name: 6sense Firmographics Company People API
  slug: open-6sense-people-api
- collection_type: open
  name: 6sense People Enrichment API
  slug: open-6sense-people-enrichment-api
- collection_type: open
  name: 6sense People Search API
  slug: open-6sense-people-search-api
common:
- group: other
  href: https://artifacts.apis.io/6sense/capabilities/6sense-capability-edges.yml
  title: 6sense Business Capability Map
  type: CapabilityMap
  url: capabilities/6sense-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.6sense.com/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://6sense.com/privacy-policy/
- group: auth
  title: ''
  type: Trust
  url: https://trust.6sense.com/
- group: other
  href: https://artifacts.apis.io/6sense/overlays/6sense-scribe-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/6sense-scribe-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/6sense/agentic-access/6sense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/6sense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/6sense/security/6sense-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/6sense-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/6sense/security/6sense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/6sense-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/6sense/authentication/6sense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/6sense-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://6sense.com
- group: docs
  title: Revenue AI Platform
  type: Documentation
  url: https://6sense.com/platform
- group: start
  title: 6sense API Portal
  type: Portal
  url: https://api.6sense.com/docs/
- group: docs
  title: API Overview
  type: Documentation
  url: https://support.6sense.com/docs/6sense-api-overview
- group: operate
  title: Knowledge Base
  type: Support
  url: https://support.6sense.com
- group: other
  title: Customers
  type: CaseStudies
  url: https://6sense.com/customers
- group: company
  title: Blog
  type: Blog
  url: https://6sense.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/6sense
- group: build
  title: 6si GitHub Org
  type: Github
  url: https://github.com/6si
- group: commercial
  title: Pricing
  type: Pricing
  url: https://6sense.com/pricing
- group: commercial
  href: https://artifacts.apis.io/6sense/plans/6sense-plans-pricing.yml
  title: API Commons Plans
  type: Plans
  url: plans/6sense-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/6sense/rate-limits/6sense-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/6sense-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/6sense/finops/6sense-finops.yml
  title: FinOps Definition
  type: FinOps
  url: finops/6sense-finops.yml
- group: design
  href: https://artifacts.apis.io/6sense/vocabulary/6sense-vocabulary.yml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/6sense-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/6sense/json-ld/6sense-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/6sense-context.jsonld
- group: agent
  href: https://artifacts.apis.io/6sense/mcp/6sense-mcp.yml
  title: 6sense MCP Server
  type: MCPServer
  url: mcp/6sense-mcp.yml
- group: build
  href: https://artifacts.apis.io/6sense/mcp/6sense-tool-crosswalk.yml
  title: MCP to REST Tool Crosswalk
  type: ToolCrosswalk
  url: mcp/6sense-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/6sense/well-known/6sense-well-known.yml
  title: Well-Known Discovery Probe
  type: WellKnown
  url: well-known/6sense-well-known.yml
- group: auth
  href: https://artifacts.apis.io/6sense/scopes/6sense-scopes.yml
  title: OAuth Scopes
  type: OAuthScopes
  url: scopes/6sense-scopes.yml
- group: agent
  href: https://artifacts.apis.io/6sense/llms/6sense-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/6sense-llms.txt
- group: design
  href: https://artifacts.apis.io/6sense/conventions/6sense-conventions.yml
  title: API Conventions
  type: Conventions
  url: conventions/6sense-conventions.yml
- group: design
  href: https://artifacts.apis.io/6sense/errors/6sense-problem-types.yml
  title: Error Catalog
  type: ErrorCatalog
  url: errors/6sense-problem-types.yml
- group: design
  href: https://artifacts.apis.io/6sense/lifecycle/6sense-lifecycle.yml
  title: API Lifecycle
  type: Lifecycle
  url: lifecycle/6sense-lifecycle.yml
- group: operate
  title: 6sense Status
  type: StatusPage
  url: https://status.6sense.com/
- group: operate
  title: Versioning and Deprecation Policy
  type: Deprecation
  url: https://api.6sense.com/docs/
- group: operate
  href: https://artifacts.apis.io/6sense/changelog/6sense-changelog.yml
  title: Change Log
  type: ChangeLog
  url: changelog/6sense-changelog.yml
- group: operate
  title: Product Release Notes
  type: ChangeLog
  url: https://support.6sense.com/docs/product-release-notes
- group: design
  href: https://artifacts.apis.io/6sense/conformance/6sense-conformance.yml
  title: Standards Conformance
  type: Conformance
  url: conformance/6sense-conformance.yml
- group: auth
  title: Compliance and Certifications
  type: Compliance
  url: https://trust.6sense.com/
- group: design
  href: https://artifacts.apis.io/6sense/asyncapi/6sense-ai-email-webhooks.yml
  title: AI Email Webhooks
  type: Webhooks
  url: asyncapi/6sense-ai-email-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/6sense/skills/_index.yml
  title: Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/6sense/data-model/6sense-data-model.yml
  title: Data Model
  type: DataModel
  url: data-model/6sense-data-model.yml
- group: design
  href: https://artifacts.apis.io/6sense/components/6sense-components.yml
  title: Embeddable Components
  type: Components
  url: components/6sense-components.yml
- group: build
  href: https://artifacts.apis.io/6sense/packages/6sense-packages.yml
  title: Packages and SDK Survey
  type: Packages
  url: packages/6sense-packages.yml
- group: docs
  title: 6sense API Reference
  type: APIReference
  url: https://api.6sense.com/docs/
- group: start
  title: Credits and Tokens for APIs
  type: GettingStarted
  url: https://support.6sense.com/docs/api-credits-api-tokens
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://6sense.com/terms-of-use/
- group: start
  title: 6sense Login
  type: Login
  url: https://login.6sense.com/
- group: build
  title: 6si GitHub Organization
  type: GitHubOrganization
  url: https://github.com/6si
- group: commercial
  href: https://artifacts.apis.io/6sense/terms/6sense-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/6sense-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/6sense/privacy/6sense-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/6sense-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/6sense/deprecation/6sense-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/6sense-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/6sense/data-license/6sense-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/6sense-data-license.yml
created: '2026-05-25'
description: 6sense Insights is a B2B revenue AI platform that identifies in-market accounts from anonymous buying signals and orchestrates marketing and sales against them. Its Signalverse intent graph, Master Company Database of roughly 76 million company accounts and predictive models power account-based marketing, advertising, AI email agents and sales intelligence. For developers, 6sense exposes six HTTP data APIs across three hosts — Company Identification, Company Firmographics, Lead Scoring, Lead Scoring and Firmographics, People Enrichment and People Search — plus the acquired AI Email (Saleswhale) API with a signed webhook surface, and a hosted remote MCP server at api.6sense.com/mcp for agent access. Access is token-based and metered against contract-year credit pools rather than list-priced plans.
finops:
- has_sources: true
  method: derived
  name: 6sense Finops
  primary_unit: ''
  service_category: ''
  slug: 6sense-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/6sense.png
json_schemas:
- name: 6sense Company
  property_count: 20
  slug: 6sense-company
- name: 6sense Enriched Contact
  property_count: 17
  slug: 6sense-contact
- name: 6sense Product Score
  property_count: 10
  slug: 6sense-score
jsonld:
- class_count: 0
  name: 6Sense Context
  property_count: 4
  slug: 6sense-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.6sense.com over HTTP requiring OAuth.
  name: 6sense MCP
  slug: 6sense-mcp
modified: '2026-08-13'
name: 6sense
nav: Providers
network: true
overview: '6sense publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Company API, Enrichment API, People API, and 2 more. Tagged areas include Account Based Marketing, Intent Data, B2B, Predictive Analytics, and Revenue.


  The 6sense catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  6sense''s developer surface includes authentication, documentation, developer portal, support, engineering blog, GitHub presence, pricing, and 45 more developer resources.'
plans:
- name: 6sense Plans Pricing
  plan_count: 4
  slug: 6sense-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 6
  name: 6sense Rate Limits
  slug: 6sense-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 6sense — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: 6sense-jsonschema-spectral-rules
scopes:
- name: 6sense Scopes
  scope_count: 1
  slug: 6sense-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 15.1
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.31
  coverage:
    artifact_dirs: 43
    catalog_earned: 85.8
    catalog_earned_first_party: 24.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 41.7
    contract_quality: 60.8
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 81.0
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/6sense/6sense-2026-06-20T162740.png
security:
- kind: authentication
  name: 6sense Authentication
  slug: 6sense-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: 6sense Domain Security
  slug: 6sense-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: 6sense Trust Center
  slug: 6sense-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: 6sense — connect an agent to the 6sense MCP server
  slug: 6sense-connect-the-mcp-server
  url: https://artifacts.apis.io/6sense/skills/6sense-connect-the-mcp-server.md
- name: 6sense — enrich and score an inbound lead
  slug: 6sense-enrich-and-score-a-lead
  url: https://artifacts.apis.io/6sense/skills/6sense-enrich-and-score-a-lead.md
- name: 6sense — find contacts at an account and enrich them
  slug: 6sense-find-and-enrich-contacts
  url: https://artifacts.apis.io/6sense/skills/6sense-find-and-enrich-contacts.md
- name: 6sense — identify an anonymous website visitor
  slug: 6sense-identify-website-visitor
  url: https://artifacts.apis.io/6sense/skills/6sense-identify-website-visitor.md
slug: 6sense
tags:
- Account Based Marketing
- Intent Data
- B2B
- Predictive Analytics
- Revenue
- Sales Intelligence
- Artificial Intelligence
- Marketing Technology
website: https://6sense.com
---

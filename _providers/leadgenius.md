---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: LeadGenius Agentic Access
  operation_count: 11
  slug: leadgenius-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://leadgenius.com/api/v1/
  baseurl_source: declared
  description: Create, update and inspect enrichment campaigns.
  name: LeadGenius Campaigns API
  phrasing_intents:
  - id: createCampaign
    intent: Create an enrichment campaign
    question: How do I create a campaign that appends new contacts to my records?
  - id: updateCampaign
    intent: Update a campaign's webhook URL
    question: How do I change the webhook URL on an existing campaign?
  phrasing_ops: 2
  slug: leadgenius-campaigns-api
- baseURL: https://leadgenius.com/api/v1/
  baseurl_source: declared
  description: Submit accounts and contacts that should be excluded from enrichment.
  name: LeadGenius Exclusion API
  phrasing_intents:
  - id: uploadExclusionRecords
    intent: Exclude accounts and contacts from enrichment
    question: How do I stop LeadGenius from enriching certain company records?
  phrasing_ops: 1
  slug: leadgenius-exclusion-api
- baseURL: https://leadgenius.com/api/v1/
  baseurl_source: declared
  description: Real-time single-record account/contact enrichment and contact append.
  name: LeadGenius Rapid Enrichment API
  phrasing_intents:
  - id: createRapidEnrichmentRequest
    intent: Submit a rapid enrichment request
    question: How do I enrich a company's record in real time?
  - id: listEnrichmentRequests
    intent: List rapid enrichment requests
    question: Which rapid enrichment requests have I submitted?
  - id: retrieveEnrichedRecord
    intent: Get an enriched record
    question: What data came back for a rapid enrichment request?
  phrasing_ops: 3
  slug: leadgenius-rapid-enrichment-api
- baseURL: https://leadgenius.com/api/v1/
  baseurl_source: declared
  description: Upload records to a campaign and retrieve enriched results.
  name: LeadGenius Records API
  phrasing_intents:
  - id: getUploadRequestSample
    intent: Get a sample upload payload for a campaign
    question: What field names and campaign identifier does a campaign need for enrichment records?
  - id: uploadRecordsToCampaign
    intent: Upload account and contact records to a campaign
    question: How do I send up to 200 account and contact records to a campaign for enrichment?
  - id: retrieveCampaignRecords
    intent: Check a campaign's status and retrieve its records
    question: Has my enrichment campaign finished, and what records came back?
  phrasing_ops: 3
  slug: leadgenius-records-api
- baseURL: https://leadgenius.com/api/v1/
  baseurl_source: declared
  description: Subscription usage and enrichment request statistics.
  name: LeadGenius Usage API
  phrasing_intents:
  - id: getApiUsageStats
    intent: Check API subscription usage
    question: How many records have I uploaded, enriched and deduplicated under my API subscription?
  - id: getEnrichmentStats
    intent: Get enrichment request statistics
    question: How many enrichment requests have I made recently?
  phrasing_ops: 2
  slug: leadgenius-usage-api
- baseURL: https://leadgenius.com/api/v1/
  baseurl_source: declared
  description: The LeadGenius Enrichment API API from LeadGenius — 0 operation(s) for leadgenius enrichment api.
  name: LeadGenius Enrichment API
  slug: leadgenius-leadgenius-enrichment-api-api
artifact_total: 21
asyncapis:
- description: ''
  name: Leadgenius Enrichment Webhooks
  slug: leadgenius-enrichment-webhooks
collections:
- collection_type: open
  name: LeadGenius Enrichment Campaigns API
  slug: open-leadgenius-campaigns-api
- collection_type: open
  name: LeadGenius Enrichment Campaigns Exclusion API
  slug: open-leadgenius-exclusion-api
- collection_type: open
  name: LeadGenius Enrichment Campaigns Rapid Enrichment API
  slug: open-leadgenius-rapid-enrichment-api
- collection_type: open
  name: LeadGenius Enrichment Campaigns Records API
  slug: open-leadgenius-records-api
- collection_type: open
  name: LeadGenius Enrichment Campaigns Usage API
  slug: open-leadgenius-usage-api
common:
- group: auth
  href: https://artifacts.apis.io/leadgenius/security/leadgenius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadgenius-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/leadgenius/agentic-access/leadgenius-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadgenius-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://leadgenius.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.leadgenius.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leadgenius.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.leadgenius.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leadgenius.com/#leadgenius-api-docs
- group: start
  title: ''
  type: SignUp
  url: https://app.leadgenius.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.leadgenius.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://support.leadgenius.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.leadgenius.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadgenius.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadgenius.com/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.leadgenius.com/legal/ccpa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leadgenius
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leadgenius/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/leadgenius
- group: other
  title: ''
  type: CaseStudies
  url: https://www.leadgenius.com/customers
- group: docs
  href: https://artifacts.apis.io/leadgenius/openapi/_original/leadgenius-enrichment-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/leadgenius-enrichment-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/leadgenius/overlays/leadgenius-enrichment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leadgenius-enrichment-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/leadgenius/authentication/leadgenius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadgenius-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadgenius/conventions/leadgenius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadgenius-conventions.yml
- group: design
  href: https://artifacts.apis.io/leadgenius/errors/leadgenius-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadgenius-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/leadgenius/rate-limits/leadgenius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadgenius-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/leadgenius/lifecycle/leadgenius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leadgenius-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leadgenius/conformance/leadgenius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadgenius-conformance.yml
- group: design
  href: https://artifacts.apis.io/leadgenius/data-model/leadgenius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadgenius-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadgenius/asyncapi/leadgenius-enrichment-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leadgenius-enrichment-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/leadgenius/mcp/leadgenius-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leadgenius-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadgenius/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/leadgenius/llms/leadgenius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadgenius-llms.txt
- group: build
  href: https://artifacts.apis.io/leadgenius/packages/leadgenius-packages.yml
  title: ''
  type: Packages
  url: packages/leadgenius-packages.yml
- group: commercial
  href: https://artifacts.apis.io/leadgenius/plans/leadgenius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadgenius-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/leadgenius/terms/leadgenius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leadgenius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leadgenius/privacy/leadgenius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leadgenius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leadgenius/eligibility/leadgenius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leadgenius-eligibility.yml
created: '2026-07-17'
description: LeadGenius provides precision B2B contact and account intelligence for go-to-market teams, combining machine learning with a global team of human researchers so every contact and account is human-verified before delivery. The company reports 400+ customers, coverage across 42 countries and 3 billion+ data records served, with products spanning contact behavioral intelligence, advanced contact tags, contact monitoring, social tracking, buying-committee coverage and privacy compliance. Its developer surface is the LeadGenius Enrichment API — a RESTful, API-key authenticated service documented at docs.leadgenius.com that supports company enrichment, contact enrichment and contact append, offered both as asynchronous Campaigns (create a campaign, upload up to 200 records per request, receive a record-finalized webhook, retrieve the enriched results) and as real-time "rapid enrichment" requests submitted and collected by id.
image: https://cdn.prod.website-files.com/688ff1b200d9d4cf5019d518/68906378722ec3a7e64df624_logo.svg
layout: provider
modified: '2026-09-16'
name: LeadGenius
nav: Providers
network: true
overview: 'LeadGenius publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Campaigns API, Exclusion API, Rapid Enrichment API, and 3 more. Tagged areas include Company, Data Enrichment, Lead Generation, Sales, and Marketing.


  The LeadGenius catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LeadGenius'' developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 29 more developer resources.'
plans:
- name: LeadGenius Plans Pricing
  plan_count: 0
  slug: leadgenius-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: LeadGenius Rate Limits
  slug: leadgenius-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: LeadGenius API Rules
  rule_count: 70
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 1
  slug: leadgenius-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.85
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 62.7
    developer_ergonomics: 8.7
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leadgenius/leadgenius-2026-07-25T224714.png
security:
- kind: authentication
  name: LeadGenius Authentication
  slug: leadgenius-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LeadGenius Domain Security
  slug: leadgenius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Append a buying committee to an account with LeadGenius
  slug: leadgenius-append-buying-committee
  url: https://artifacts.apis.io/leadgenius/skills/leadgenius-append-buying-committee.md
- name: Run a batch enrichment campaign with LeadGenius
  slug: leadgenius-batch-campaign-enrichment
  url: https://artifacts.apis.io/leadgenius/skills/leadgenius-batch-campaign-enrichment.md
- name: Enrich a company in real time with LeadGenius
  slug: leadgenius-rapid-enrich-account
  url: https://artifacts.apis.io/leadgenius/skills/leadgenius-rapid-enrich-account.md
slug: leadgenius
tags:
- Company
- Data Enrichment
- Lead Generation
- Sales
- Marketing
- B2B Data
- Contact Data
- Firmographics
- Go-To-Market
- Account Based Marketing
website: https://leadgenius.com
---

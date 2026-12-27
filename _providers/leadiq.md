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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: LeadIQ Agentic Access
  operation_count: 25
  slug: leadiq-agentic-access
  summary_line: 25 operations · 15 acting
api_count: 2
apis:
- description: Remote Model Context Protocol server at https://mcp.leadiq.com/mcp exposing LeadIQ's verified B2B contact and company intelligence to AI agents over Streamable HTTP. Seventeen tools — EnrichPeople, En
  name: LeadIQ MCP Server
  slug: leadiq-mcp-server
- baseURL: https://mcp.leadiq.com/mcp
  baseurl_source: declared
  description: The account API from LeadIQ — 1 operation(s) for account.
  name: LeadIQ Account API
  phrasing_intents:
  - id: getV1Whoami
    intent: Identify the account behind my credentials
    question: Which account does my API key belong to?
  phrasing_ops: 1
  slug: leadiq-account-api
- baseURL: https://mcp.leadiq.com/mcp
  baseurl_source: declared
  description: The lists API from LeadIQ — 5 operation(s) for lists.
  name: LeadIQ Lists API
  phrasing_intents:
  - id: postV1Lists
    intent: Create a prospect list
    question: How do I create a new list to store prospects?
  - id: getV1Lists
    intent: List my prospect lists
    question: Which prospect lists do I own or collaborate on?
  - id: getV1ListsByListId
    intent: Get a prospect list
    question: What are the details of one prospect list?
  - id: getV1ListsByListIdProspects
    intent: List prospects in a list
    question: Who are the prospects in one of my lists?
  - id: postV1ListsByListIdProspects
    intent: Save a prospect to a list
    question: How do I add a person to a prospect list?
  - id: postV1ListsByListIdProspectsBatch
    intent: Save many prospects to a list in one call
    question: Can I add up to 100 prospects to a list in a single request?
  - id: postV1ListsByListIdProspectsByProspectId
    intent: Attach an existing prospect to a list
    question: How do I attach a prospect I already own to a list?
  phrasing_ops: 7
  slug: leadiq-lists-api
- baseURL: https://mcp.leadiq.com/mcp
  baseurl_source: declared
  description: The prospects API from LeadIQ — 5 operation(s) for prospects.
  name: LeadIQ Prospects API
  phrasing_intents:
  - id: getV1Prospects
    intent: Search or list prospects across all leads
    question: How do I find a person across every lead I own?
  - id: postV1Prospects
    intent: Save a prospect without a list
    question: How do I add a person to my leads without putting them on a list?
  - id: getV1VerifyEmail
    intent: Verify an email address without creating a lead
    question: Can I check whether an email address is valid before saving a prospect?
  - id: getV1ProspectsByProspectId
    intent: Get a prospect by prospect ID
    question: How do I look up one prospect by its prospect ID?
  - id: postV1ProspectsByProspectIdVerifyEmail
    intent: Verify the email on an existing prospect
    question: How do I re-verify the email on a prospect I already have?
  - id: postV1ProspectsByProspectIdExportSalesforce
    intent: Export a prospect into Salesforce
    question: How do I create or enrich a Lead or Contact in Salesforce from a prospect?
  phrasing_ops: 6
  slug: leadiq-prospects-api
- baseURL: https://mcp.leadiq.com/mcp
  baseurl_source: declared
  description: The company-lists API from LeadIQ — 5 operation(s) for company-lists.
  name: LeadIQ Company Lists API
  phrasing_intents:
  - id: getV1CompanyLists
    intent: List company lists
    question: What company lists have I saved?
  - id: postV1CompanyLists
    intent: Create a company list
    question: How do I create a new company list?
  - id: getV1CompanyListsByListId
    intent: Get a company list
    question: What is in one of my company lists?
  - id: patchV1CompanyListsByListId
    intent: Rename or redescribe a company list
    question: Can I rename a company list?
  - id: deleteV1CompanyListsByListId
    intent: Delete a company list
    question: How do I permanently delete a company list?
  - id: getV1CompanyListsByListIdCompanies
    intent: List the companies in a company list
    question: Which companies are in one of my company lists?
  - id: postV1CompanyListsByListIdCompanies
    intent: Add a company to a company list
    question: How do I add a company to a company list?
  - id: postV1CompanyListsByListIdCompaniesBatch
    intent: Add many companies to a company list
    question: Can I add up to 100 companies to a list in one call?
  phrasing_ops: 9
  slug: leadiq-company-lists-api
- baseURL: https://mcp.leadiq.com/mcp
  baseurl_source: declared
  description: The salesforce API from LeadIQ — 1 operation(s) for salesforce.
  name: LeadIQ Salesforce API
  phrasing_intents:
  - id: postV1SalesforceFindDuplicates
    intent: Check people against Salesforce for duplicates
    question: Does this person already exist as a Lead or Contact in my Salesforce?
  phrasing_ops: 1
  slug: leadiq-salesforce-api
- baseURL: https://api.leadiq.com
  baseurl_source: declared
  description: Single GraphQL endpoint exposing all LeadIQ queries and mutations.
  name: LeadIQ Graph QL API
  phrasing_intents:
  - id: executeGraphQL
    intent: Run a GraphQL query or mutation
    question: How do I search people or companies with LeadIQ?
  phrasing_ops: 1
  slug: leadiq-graph-ql-api
artifact_total: 25
collections:
- collection_type: open
  name: LeadIQ Data API
  slug: open-leadiq-data-api
- collection_type: open
  name: LeadIQ Data GraphQL API
  slug: open-leadiq-graphql-api
- collection_type: open
  name: Prospector API
  slug: open-leadiq-prospector-api
common:
- group: other
  href: https://artifacts.apis.io/leadiq/capabilities/leadiq-capability-edges.yml
  title: LeadIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/leadiq-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/leadiq/dataiq-api-specs/issues
- group: agent
  href: https://artifacts.apis.io/leadiq/agentic-access/leadiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadiq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/leadiq/security/leadiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadiq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/leadiq/authentication/leadiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadiq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leadiq/scopes/leadiq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leadiq-scopes.yml
- group: agent
  href: https://artifacts.apis.io/leadiq/mcp/leadiq-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadiq-mcp.yml
- group: build
  href: https://artifacts.apis.io/leadiq/mcp/leadiq-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/leadiq-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/leadiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/leadiq/well-known/leadiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadiq-well-known.yml
- group: design
  href: https://artifacts.apis.io/leadiq/conventions/leadiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadiq-conventions.yml
- group: design
  href: https://artifacts.apis.io/leadiq/errors/leadiq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadiq-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/leadiq/rate-limits/leadiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadiq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leadiq/plans/leadiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadiq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadiq/lifecycle/leadiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leadiq-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leadiq.com
- group: design
  href: https://artifacts.apis.io/leadiq/conformance/leadiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadiq-conformance.yml
- group: design
  href: https://artifacts.apis.io/leadiq/data-model/leadiq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadiq-data-model.yml
- group: build
  href: https://artifacts.apis.io/leadiq/packages/leadiq-packages.yml
  title: ''
  type: Packages
  url: packages/leadiq-packages.yml
- group: agent
  href: https://artifacts.apis.io/leadiq/llms/leadiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadiq-llms.txt
- group: other
  href: https://artifacts.apis.io/leadiq/overlays/leadiq-prospector-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leadiq-prospector-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/leadiq/overlays/leadiq-graphql-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leadiq-graphql-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/leadiq/graphql/leadiq.graphql
  title: ''
  type: GraphQL
  url: graphql/leadiq.graphql
- group: company
  title: ''
  type: Website
  url: https://leadiq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.leadiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://leadiqhelp.zendesk.com/hc/en-us/sections/29405194605723-API
- group: docs
  title: ''
  type: APIReference
  url: https://developer.leadiq.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://leadiqhelp.zendesk.com/hc/en-us/articles/29375289152795-LeadIQ-Public-API-Guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leadiq
- group: commercial
  title: ''
  type: Pricing
  url: https://leadiq.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://leadiq.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://account.leadiq.com/login
- group: company
  title: ''
  type: Blog
  url: https://leadiq.com/blog
- group: other
  title: ''
  type: Podcast
  url: https://leadiq.com/podcast
- group: other
  title: ''
  type: CaseStudies
  url: https://leadiq.com/case-studies
- group: operate
  title: ''
  type: Support
  url: https://leadiqhelp.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: Status
  url: https://status.leadiq.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadiq.com/legal/privacy-policy
- group: commercial
  title: ''
  type: PrivacyCenter
  url: https://leadiq.com/privacy-center
- group: other
  title: ''
  type: CookiePolicy
  url: https://leadiq.com/legal/cookie-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadiq.com/legal/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://leadiq.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://leadiq.com/contact
- group: build
  title: ''
  type: Integrations
  url: https://leadiq.com/integrations/overview
- group: other
  title: LeadIQ MCP
  type: Product
  url: https://leadiq.com/leadiq-mcp
- group: other
  title: ''
  type: Repository
  url: https://github.com/leadiq
- group: other
  title: ''
  type: APIRepository
  url: https://github.com/leadiq/dataiq-api-specs
- group: build
  title: ''
  type: APISamples
  url: https://github.com/leadiq/api-samples
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leadiq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/leadiq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@LeadIQ
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/leadiq
- group: other
  title: ''
  type: G2
  url: https://www.g2.com/products/leadiq/reviews
- group: commercial
  href: https://artifacts.apis.io/leadiq/terms/leadiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leadiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leadiq/privacy/leadiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leadiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leadiq/eligibility/leadiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leadiq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leadiq/ai-preferences/leadiq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leadiq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leadiq/data-license/leadiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leadiq-data-license.yml
created: '2026-05-25'
description: 'LeadIQ is a B2B sales intelligence and contact data platform headquartered in Santa Clara, California (with engineering in Singapore and Brisbane) that helps outbound sales teams identify, capture, enrich, and engage prospects across Salesforce, HubSpot, Outreach, Salesloft, Gong, and other revenue tools. The product portfolio includes Prospector (Chrome extension for contact capture with verified work emails and direct-dial mobile phones), Scribe (AI message writer), Refresh / CRM Enrichment (continuous contact and account hygiene for Salesforce and HubSpot), Champion Tracking (job-change alerts on existing contacts), AI Account Prospecting (ICP-fit account and persona discovery), and Lando — an agentic AI assistant that fuses first-party CRM data with LeadIQ''s third-party intelligence behind a conversational interface. LeadIQ exposes a public GraphQL Data API at https://api.leadiq.com/graphql for programmatic people search, company search, advanced grouped search, prospect-list
  management, usage reporting, and data-feedback submission, authenticated via HTTP Basic auth with an API key issued in the LeadIQ dashboard. The same API surface is also reachable through a Model Context Protocol (MCP) server so AI agents (including Claude) can query verified contact and account data conversationally. LeadIQ actually runs three programmable surfaces over one data core: the GraphQL Data API, a REST Prospector API at https://prospector.leadiq.com described by an OpenAPI 3.1.0 document LeadIQ serves publicly (14 operations for lists, prospects, email verification, Salesforce export and caller identity), and a remote MCP connector at https://mcp.leadiq.com/mcp with seventeen tools behind OAuth 2.0 and dynamic client registration. The published rate limit is 60 requests/minute (Standard), with credit-based metering in Universal Credits where a verified work email costs 1 UC, a direct phone 10 UC, company firmographics 3 UC and a profile 0.1 UC. All plans get 50 one-off test
  calls; sustained API access is sales-gated.'
finops:
- has_sources: true
  method: derived
  name: LeadIQ Finops
  primary_unit: 1 user/50 credits
  service_category: ''
  slug: leadiq-finops
  template: false
graphqls:
- description: Public GraphQL Data API exposing LeadIQ's verified B2B contact and company intelligence. Supports people search by name + company / domain / LinkedIn URL / email, company search by name or domain, gro
  name: LeadIQ GraphQL API
  slug: leadiq-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leadiq.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.leadiq.com over streamable HTTP requiring OAuth; 17 tools listed.
  name: LeadIQ MCP Connector
  slug: leadiq-mcp-connector
modified: '2026-08-13'
name: LeadIQ
nav: Providers
network: true
overview: 'LeadIQ publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Lists API, Prospects API, and 4 more. Tagged areas include Sales Intelligence, B2B Data, Contact Data, Lead Generation, and Prospecting.


  The LeadIQ catalog on APIs.io includes 1 Spectral governance ruleset.


  LeadIQ''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 51 more developer resources.'
plans:
- name: LeadIQ Plans Pricing
  plan_count: 3
  slug: leadiq-plans-pricing
- name: LeadIQ Price Estimates
  plan_count: 0
  slug: leadiq-price-estimates
random_paper: 24
rate_limits:
- limit_count: 2
  name: LeadIQ Rate Limits
  slug: leadiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: LeadIQ API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: leadiq-rules
scopes:
- name: LeadIQ Scopes
  scope_count: 2
  slug: leadiq-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.88
  coverage:
    artifact_dirs: 39
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 65.6
    developer_ergonomics: 57.6
    discoverability: 68.3
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 16.7
      derived: 0
      marker_coverage: 83.3
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leadiq/leadiq-2026-06-20T184350.png
security:
- kind: authentication
  name: LeadIQ Authentication
  slug: leadiq-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: LeadIQ Domain Security
  slug: leadiq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: leadiq-build-icp-prospect-list
  slug: leadiq-build-icp-prospect-list
  url: https://artifacts.apis.io/leadiq/skills/leadiq-build-icp-prospect-list.md
- name: leadiq-enrich-known-contacts
  slug: leadiq-enrich-known-contacts
  url: https://artifacts.apis.io/leadiq/skills/leadiq-enrich-known-contacts.md
- name: leadiq-mcp-agent-operations
  slug: leadiq-mcp-agent-operations
  url: https://artifacts.apis.io/leadiq/skills/leadiq-mcp-agent-operations.md
- name: leadiq-save-and-export-prospects
  slug: leadiq-save-and-export-prospects
  url: https://artifacts.apis.io/leadiq/skills/leadiq-save-and-export-prospects.md
slug: leadiq
tags:
- Sales Intelligence
- B2B Data
- Contact Data
- Lead Generation
- Prospecting
- CRM Enrichment
- Sales Engagement
- GraphQL
- MCP
- Revenue Operations
- Go-To-Market
- Data Enrichment
website: https://leadiq.com
---

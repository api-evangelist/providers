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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: RocketReach Agentic Access
  operation_count: 17
  slug: rocketreach-agentic-access
  summary_line: 17 operations · 6 acting
api_count: 5
apis:
- baseURL: https://api.rocketreach.co/api/v2
  baseurl_source: declared
  description: Retrieve and manage RocketReach API account details, generate new API keys, and inspect plan, lookup credit balance, export credit balance, and Universal Credits usage. Provides both legacy account en
  name: RocketReach Account API
  phrasing_intents:
  - id: get_account
    intent: Get my RocketReach account details
    question: How do I check my current RocketReach account details?
  - id: create_new_api_key
    intent: Create a new API key
    question: How do I generate a new API key for my RocketReach account?
  - id: get_universal_account
    intent: Get my Universal API account details
    question: How do I retrieve the account details for my Universal API subscription?
  phrasing_ops: 3
  slug: rocketreach-account-api
- baseURL: https://api.rocketreach.co/api/v2
  baseurl_source: declared
  description: The Company Data API API from RocketReach — 5 operation(s) for company data api.
  name: RocketReach Company Data API
  phrasing_intents:
  - id: create_company_search
    intent: Search companies by keyword
    question: How do I find companies matching a keyword?
  - id: create_company_lookup
    intent: Look up a company by domain or ticker
    question: How do I get company data from a domain name?
  - id: create_person_and_company_lookup
    intent: Look up a person and their company
    question: How do I find a person's profile and their current employer?
  - id: create_universal_company_search
    intent: Search companies with the universal search
    question: How do I search companies with the universal company search?
  - id: create_universal_company_lookup
    intent: Look up a company with the universal lookup
    question: How do I look up a company by domain with the universal lookup?
  phrasing_ops: 5
  slug: rocketreach-company-data-api-api
- baseURL: https://api.rocketreach.co/api/v2
  baseurl_source: declared
  description: The People Data API API from RocketReach — 9 operation(s) for people data api.
  name: RocketReach People Data API
  phrasing_intents:
  - id: create_person_lookup
    intent: Look up a person by name and employer
    question: How do I find a person's profile when I know their name and current employer?
  - id: check_person_lookup_status
    intent: Check the status of person lookup requests
    question: How do I check whether my person lookup requests have finished?
  - id: create_person_search
    intent: Search people by keyword
    question: How do I search for people matching a keyword?
  - id: create_person_and_company_lookup
    intent: Look up a person and their company
    question: How do I look up a person's profile along with their company?
  - id: create_person_bulk_lookup
    intent: Bulk lookup people by criteria
    question: How do I look up many people at once by criteria?
  - id: create_universal_person_search
    intent: Universal search for people
    question: How do I search people across all sources with the universal search?
  - id: create_universal_person_lookup
    intent: Look up a person with universal enrichment
    question: How do I look up a person with detailed enrichment data?
  - id: create_universal_person_bulk_lookup
    intent: Bulk lookup people with universal enrichment
    question: How do I bulk look up people with universal enrichment?
  phrasing_ops: 9
  slug: rocketreach-people-data-api-api
artifact_total: 40
asyncapis:
- description: ''
  name: Rocketreach Webhooks
  slug: rocketreach-webhooks
collections:
- collection_type: open
  name: RocketReach Account API
  slug: open-rocketreach-account-api
- collection_type: open
  name: RocketReach Account Company Data API API
  slug: open-rocketreach-company-data-api-api
- collection_type: open
  name: RocketReach Company Lookup API
  slug: open-rocketreach-company-lookup-api
- collection_type: open
  name: RocketReach Company Search API
  slug: open-rocketreach-company-search-api
- collection_type: open
  name: RocketReach Account People Data API API
  slug: open-rocketreach-people-data-api-api
- collection_type: open
  name: RocketReach People Lookup API
  slug: open-rocketreach-people-lookup-api
- collection_type: open
  name: RocketReach People Search API
  slug: open-rocketreach-people-search-api
common:
- group: other
  href: https://artifacts.apis.io/rocketreach/capabilities/rocketreach-capability-edges.yml
  title: RocketReach Business Capability Map
  type: CapabilityMap
  url: capabilities/rocketreach-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://rocketreach.co/resources/feed/
- group: agent
  href: https://artifacts.apis.io/rocketreach/agentic-access/rocketreach-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rocketreach-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rocketreach/security/rocketreach-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rocketreach-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rocketreach/security/rocketreach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocketreach-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rocketreach/authentication/rocketreach-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rocketreach-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://rocketreach.co
- group: company
  title: ''
  type: Website
  url: https://rocketreach.co
- group: start
  title: ''
  type: APIPortal
  url: https://rocketreach.co/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rocketreach.co/
- group: docs
  title: API Reference
  type: Documentation
  url: https://docs.rocketreach.co/reference/rocketreach-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rocketreach.co/reference/rocketreach-api
- group: docs
  title: Universal Credits Overview
  type: Documentation
  url: https://docs.rocketreach.co/reference/universal-credits-overview
- group: design
  title: ''
  type: Webhooks
  url: https://docs.rocketreach.co/reference/webhooks
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.rocketreach.co/reference/rate-limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.rocketreach.co/reference/responses-and-errors
- group: operate
  title: ''
  type: FAQ
  url: https://docs.rocketreach.co/reference/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://rocketreach.co/pricing
- group: start
  title: ''
  type: Signup
  url: https://rocketreach.co/signup
- group: start
  title: ''
  type: Login
  url: https://rocketreach.co/login
- group: operate
  title: API Support
  type: Support
  url: mailto:api@rocketreach.co
- group: company
  title: ''
  type: Blog
  url: https://rocketreach.co/blog
- group: other
  title: ''
  type: Company
  url: https://rocketreach.co/company
- group: company
  title: ''
  type: Careers
  url: https://rocketreach.co/careers
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rocketreach.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rocketreach.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rocketreach.co/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rocketreach
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RocketReach
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/rocketreach
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@rocketreach
- group: build
  title: Salesforce Integration
  type: Integrations
  url: https://rocketreach.co/integrations/salesforce
- group: build
  title: HubSpot Integration
  type: Integrations
  url: https://rocketreach.co/integrations/hubspot
- group: build
  title: Zapier Integration
  type: Integrations
  url: https://rocketreach.co/integrations/zapier
- group: build
  title: LinkedIn Chrome Extension
  type: Integrations
  url: https://chromewebstore.google.com/detail/rocketreach-find-email-ph/oeglkmmgnoojkmdfkpeofkflckjdjbpe
- group: agent
  href: https://artifacts.apis.io/rocketreach/mcp/rocketreach-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rocketreach-mcp.yml
- group: build
  href: https://artifacts.apis.io/rocketreach/mcp/rocketreach-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rocketreach-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rocketreach/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rocketreach/llms/rocketreach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rocketreach-llms.txt
- group: agent
  href: https://artifacts.apis.io/rocketreach/well-known/rocketreach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rocketreach-well-known.yml
- group: other
  href: https://artifacts.apis.io/rocketreach/well-known/rocketreach-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/rocketreach-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/rocketreach/well-known/rocketreach-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rocketreach-security.txt
- group: build
  href: https://artifacts.apis.io/rocketreach/packages/rocketreach-packages.yml
  title: ''
  type: Packages
  url: packages/rocketreach-packages.yml
- group: build
  href: https://artifacts.apis.io/rocketreach/packages/rocketreach-packages.yml
  title: RocketReach Python SDK
  type: SDKs
  url: packages/rocketreach-packages.yml
- group: operate
  href: https://artifacts.apis.io/rocketreach/rate-limits/rocketreach-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rocketreach-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rocketreach/plans/rocketreach-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rocketreach-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rocketreach/errors/rocketreach-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rocketreach-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rocketreach/lifecycle/rocketreach-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rocketreach-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rocketreach.co
- group: operate
  href: https://artifacts.apis.io/rocketreach/lifecycle/rocketreach-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rocketreach-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rocketreach/conventions/rocketreach-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rocketreach-conventions.yml
- group: design
  href: https://artifacts.apis.io/rocketreach/conformance/rocketreach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rocketreach-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rocketreach/scopes/rocketreach-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rocketreach-scopes.yml
- group: design
  href: https://artifacts.apis.io/rocketreach/data-model/rocketreach-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rocketreach-data-model.yml
- group: design
  href: https://artifacts.apis.io/rocketreach/asyncapi/rocketreach-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rocketreach-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/rocketreach/security/rocketreach-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rocketreach-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rocketreach/security/rocketreach-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rocketreach-trust-center.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rocketreach
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rocketreach.co/reference/rocketreach-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rocketreach.co/
- group: start
  title: ''
  type: SignUp
  url: https://rocketreach.co/signup
- group: commercial
  href: https://artifacts.apis.io/rocketreach/terms/rocketreach-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rocketreach-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rocketreach/privacy/rocketreach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rocketreach-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rocketreach/eligibility/rocketreach-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rocketreach-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rocketreach/ai-preferences/rocketreach-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rocketreach-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rocketreach/data-license/rocketreach-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rocketreach-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rocketreach/rocketreach-mcp-plugin
created: '2026-05-25'
description: RocketReach is a Seattle-based B2B contact data and sales intelligence provider that maintains a database of 700M+ professional profiles and 60M+ companies and exposes it through a REST API for email, phone, and social-handle discovery plus company firmographics. The platform is used for sales prospecting, recruiting, marketing enrichment, and CRM hydration, with results returned as structured profile and company objects and optional webhook delivery for asynchronous lookups.
features:
- 700M+ professional profiles and 60M+ companies in the RocketReach database
- REST API for People Lookup, People Search, Company Lookup, Company Search, and Account management
- Single, bulk (up to 100 queries), and combined person+company lookups
- Universal API surface (/api/v2/universal/*) unifying lookup and search across people and companies
- Asynchronous lookup results delivered via webhooks with signed payloads and RR-Request-ID correlation
- Status polling endpoints for in-progress lookups (/person/checkStatus, /universal/person/check_status)
- Cached and fully verified email return modes (return_cached_emails flag; default flips Sept 1, 2026)
- Premium, standard, phone, enrich, and bulk lookup types with credit-aware pricing
- LinkedIn URL, name+employer, profile id, email, and NPI number resolvers
- Tiered rate limits (Essentials, Pro, Ultimate, Custom) plus a 10-req/sec global ceiling with Retry-After headers on 429s
- API key authentication via Api-Key header; keys generated and rotated from Account Settings
- Salesforce, HubSpot, Outreach, SalesLoft, Zapier, and Chrome extension integrations
finops:
- has_sources: true
  method: derived
  name: RocketReach Finops
  primary_unit: seat
  service_category: ''
  slug: rocketreach-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rocketreach.png
layout: provider
mcp_servers:
- description: RocketReach ships a first-party, hosted Model Context Protocol server that exposes its people and company search and lookup surface as MCP tools. The agent authenticates once via OAuth 2.1 with PKCE a
  name: RocketReach MCP Server
  slug: rocketreach-mcp-server
modified: '2026-10-06'
name: RocketReach
nav: Providers
network: true
overview: 'RocketReach publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Company Data API, and People Data API. Tagged areas include B2B, Contact Data, Email Lookup, Phone Lookup, and Sales Intelligence.


  The RocketReach catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  RocketReach''s developer surface includes authentication, developer portal, documentation, getting-started guide, FAQ, pricing, signup flow, and 60 more developer resources.'
plans:
- name: RocketReach Plans Pricing
  plan_count: 5
  slug: rocketreach-plans-pricing
- name: RocketReach Price Estimates
  plan_count: 0
  slug: rocketreach-price-estimates
random_paper: 3
rate_limits:
- limit_count: 0
  name: RocketReach Rate Limits
  slug: rocketreach-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: RocketReach API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: rocketreach-rules
scopes:
- name: RocketReach Scopes
  scope_count: 1
  slug: rocketreach-scopes
  summary_line: 1 scope · authorization_code/refresh_token
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.44
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 64.5
    developer_ergonomics: 69.8
    discoverability: 90.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 70.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rocketreach/rocketreach-2026-06-20T193159.png
security:
- kind: authentication
  name: RocketReach Authentication
  slug: rocketreach-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: RocketReach Domain Security
  slug: rocketreach-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RocketReach Vulnerability Disclosure
  slug: rocketreach-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: RocketReach Trust Center
  slug: rocketreach-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: build-list
  slug: rocketreach-build-list
  url: https://artifacts.apis.io/rocketreach/skills/rocketreach-build-list.md
- name: enrich-company
  slug: rocketreach-enrich-company
  url: https://artifacts.apis.io/rocketreach/skills/rocketreach-enrich-company.md
- name: enrich-person
  slug: rocketreach-enrich-person
  url: https://artifacts.apis.io/rocketreach/skills/rocketreach-enrich-person.md
- name: prospect
  slug: rocketreach-prospect
  url: https://artifacts.apis.io/rocketreach/skills/rocketreach-prospect.md
- name: read-the-docs
  slug: rocketreach-read-the-docs
  url: https://artifacts.apis.io/rocketreach/skills/rocketreach-read-the-docs.md
slug: rocketreach
tags:
- B2B
- Contact Data
- Email Lookup
- Phone Lookup
- Sales Intelligence
- Lead Generation
- People Search
- Company Search
- Data Enrichment
- Prospecting
- Recruiting
- Webhook
website: https://rocketreach.co
---

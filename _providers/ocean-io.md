---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Ocean.io Agentic Access
  operation_count: 26
  slug: ocean-io-agentic-access
  summary_line: 26 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.ocean.io
  baseurl_source: declared
  description: The Autocomplete API from Ocean.io — 5 operation(s) for autocomplete.
  name: Ocean.io Autocomplete API
  phrasing_intents:
  - id: autoCompleteCompany
    intent: Autocomplete company names
    question: How do I suggest company names as a user types a company's name?
  - id: autoCompleteKeywords
    intent: Autocomplete keyword suggestions
    question: How do I suggest keywords as a user types?
  - id: autoCompleteJobTitles
    intent: Autocomplete job titles
    question: How do I suggest job titles as a user types?
  - id: autoCompleteLocations
    intent: Autocomplete location names
    question: How do I suggest cities or countries as a user types a location?
  - id: autoCompleteSkills
    intent: Autocomplete skills
    question: How do I suggest skills as a user types?
  phrasing_ops: 5
  slug: ocean-io-autocomplete-api
- baseURL: https://api.ocean.io
  baseurl_source: declared
  description: The Enrich API from Ocean.io — 4 operation(s) for enrich.
  name: Ocean.io Enrich API
  phrasing_intents:
  - id: enrichCompany
    intent: Enrich one company with data
    question: How do I get firmographics and people for a single company?
  - id: enrichPerson
    intent: Enrich one person with data
    question: How do I find a person's email and phone by name and company?
  - id: enrichCompanies
    intent: Enrich many companies in bulk
    question: How do I enrich a batch of companies and get results by webhook?
  - id: enrichPeople
    intent: Match and enrich people against a database
    question: How do I match people against Ocean's database and get more info about them?
  phrasing_ops: 4
  slug: ocean-io-enrich-api
- baseURL: https://api.ocean.io
  baseurl_source: declared
  description: The Lookup API from Ocean.io — 2 operation(s) for lookup.
  name: Ocean.io Lookup API
  phrasing_intents:
  - id: lookupCompanies
    intent: Lookup and enrich companies by domain
    question: How do I enrich company profiles from a list of domains?
  - id: lookupPeople
    intent: Lookup and enrich people by LinkedIn handle or Ocean ID
    question: How do I find people by their LinkedIn handle?
  phrasing_ops: 2
  slug: ocean-io-lookup-api
- baseURL: https://api.ocean.io
  baseurl_source: declared
  description: The Ocean.io API Documentation API from Ocean.io — 0 operation(s) for ocean.io api documentation.
  name: Ocean.io API Documentation API
  slug: ocean-io-ocean-io-api-documentation-api
- baseURL: https://api.ocean.io
  baseurl_source: declared
  description: The Other API from Ocean.io — 3 operation(s) for other.
  name: Ocean.io Other API
  phrasing_intents:
  - id: getDataFieldsPublic
    intent: List industries, technologies and regions
    question: Which industries and industry categories can I search?
  - id: getCreditBalance
    intent: Check my credit balance
    question: How many credits do I have left?
  - id: warmupCompanies
    intent: Check and add companies to the database
    question: Can I check whether a company is in Ocean's database and add it if missing?
  phrasing_ops: 3
  slug: ocean-io-other-api
- baseURL: https://api.ocean.io
  baseurl_source: declared
  description: The Reveal API from Ocean.io — 2 operation(s) for reveal.
  name: Ocean.io Reveal API
  phrasing_intents:
  - id: revealEmails
    intent: Reveal people's emails and statuses
    question: How do I get the email addresses and verification status of a list of people?
  - id: revealPhones
    intent: Reveal people's phones and statuses
    question: How do I get the phone numbers and verification status of a list of people?
  phrasing_ops: 2
  slug: ocean-io-reveal-api
- baseURL: https://api.ocean.io
  baseurl_source: declared
  description: The Search API from Ocean.io — 6 operation(s) for search.
  name: Ocean.io Search API
  phrasing_intents:
  - id: searchCompanies
    intent: 'Deprecated: Find lookalike companies (v2)'
    question: Is there still a v2 endpoint for looking up companies by filters?
  - id: searchCompaniesV3
    intent: Find lookalike companies (v3)
    question: How do I find companies that look like a given company?
  - id: searchPeople
    intent: 'Deprecated: Search people by filters (v2)'
    question: Is there a v2 endpoint for searching people by filters?
  - id: searchPeopleV3
    intent: Find lookalike people (v3)
    question: How do I find people who look like a given person?
  - id: searchPeopleV3Preview
    intent: Preview lookalike people with company info
    question: Can I preview people with company information before committing to a full search?
  - id: previewSearchCompaniesV3
    intent: Preview lookalike companies
    question: Can I preview companies that look like a given company?
  phrasing_ops: 6
  slug: ocean-io-search-api
- baseURL: https://api.ocean.io
  baseurl_source: declared
  description: The Segmentation API from Ocean.io — 4 operation(s) for segmentation.
  name: Ocean.io Segmentation API
  phrasing_intents:
  - id: getSegmentation
    intent: Get a segmentation and its segments
    question: What segments and traits are in a segmentation once it's done?
  - id: createSegmentation
    intent: Segment a list of company domains
    question: How do I group a set of company domains into segments?
  - id: addMarkedDomains
    intent: Mark domains as good or poor fit for a segmentation
    question: How do I steer a segmentation toward good-fit companies?
  - id: attributeSegmentationDomains
    intent: Attribute domains to segments in a completed segmentation
    question: How do I assign each company domain to its closest segment?
  phrasing_ops: 4
  slug: ocean-io-segmentation-api
artifact_total: 25
asyncapis:
- description: ''
  name: Ocean Io Webhooks
  slug: ocean-io-webhooks
collections:
- collection_type: open
  name: Ocean.io API Documentation
  slug: open-ocean-io-api
common:
- group: other
  href: https://artifacts.apis.io/ocean-io/capabilities/ocean-io-capability-edges.yml
  title: Ocean.io Business Capability Map
  type: CapabilityMap
  url: capabilities/ocean-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ocean-io/overlays/ocean-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocean-io-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://ocean.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ocean.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://app.ocean.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.ocean.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.ocean.io/docs/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://ocean.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ocean.io/
- group: design
  href: https://artifacts.apis.io/ocean-io/lifecycle/ocean-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ocean-io-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ocean-io/authentication/ocean-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ocean-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ocean-io/scopes/ocean-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ocean-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ocean-io/conventions/ocean-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ocean-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ocean-io/errors/ocean-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ocean-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ocean-io/asyncapi/ocean-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ocean-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ocean-io/data-model/ocean-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ocean-io-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ocean-io/mcp/ocean-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ocean-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/ocean-io/mcp/ocean-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ocean-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ocean-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ocean-io/llms/ocean-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocean-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ocean-io/well-known/ocean-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ocean-io-well-known.yml
- group: design
  href: https://artifacts.apis.io/ocean-io/conformance/ocean-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ocean-io-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ocean.io/
- group: build
  href: https://artifacts.apis.io/ocean-io/packages/ocean-io-packages.yml
  title: ''
  type: Packages
  url: packages/ocean-io-packages.yml
- group: agent
  href: https://artifacts.apis.io/ocean-io/agentic-access/ocean-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ocean-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ocean-io/security/ocean-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ocean-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ocean-io/security/ocean-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocean-io-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ocean-io/plans/ocean-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ocean-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ocean-io/rate-limits/ocean-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ocean-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ocean-io/finops/ocean-io-finops.yml
  title: ''
  type: FinOps
  url: finops/ocean-io-finops.yml
created: '2026-05-08'
description: 'Ocean.io is a B2B go-to-market data platform built around lookalike intelligence: give it a domain or a set of closed-won customers and it returns the most similar companies from a database of 67M company profiles and 250M+ employee records, each carrying 100+ signals assembled from the open web. Alongside the web app it ships a public REST API at api.ocean.io covering company and people search (filter, Boolean and lookalike), company and person enrichment, domain and LinkedIn-handle lookup, verified email and phone reveal, autocomplete for filter values, and a stateful segmentation service that clusters a customer list into scored segments and attributes new domains to the closest one. The API is documented with a public OpenAPI 3.1 document, meters every call from a single credit pool, delivers batch and reveal results by webhook callback, and is also exposed to agents through a first-party hosted MCP server at api.ocean.io/mcp.'
finops:
- has_sources: true
  method: derived
  name: Ocean.io Finops
  primary_unit: subscription
  service_category: ''
  slug: ocean-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ocean-io.png
layout: provider
mcp_servers:
- description: Ocean.io publishes a first-party hosted (remote) MCP server that exposes the company/people data API to any MCP-aware client. It is a single HTTPS endpoint the client POSTs to; authentication is the s
  name: Ocean.io MCP Server
  slug: ocean-data-api
modified: '2026-09-16'
name: Ocean.io
nav: Providers
network: true
overview: 'Ocean.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Autocomplete API, Enrich API, Lookup API, and 5 more. Tagged areas include Sales Intelligence, B2B, Data Enrichment, Lookalike, and Account Based Marketing.


  The Ocean.io catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ocean.io''s developer surface includes documentation, API reference, getting-started guide, pricing, authentication, and 25 more developer resources.'
plans:
- name: Ocean.io Plans Pricing
  plan_count: 3
  slug: ocean-io-plans-pricing
- name: Ocean.io Price Estimates
  plan_count: 0
  slug: ocean-io-price-estimates
random_paper: 19
rate_limits:
- limit_count: 6
  name: Ocean.io Rate Limits
  slug: ocean-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Ocean.io API Rules
  rule_count: 53
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 5
  slug: ocean-io-rules
scopes:
- name: Ocean.io Scopes
  scope_count: 0
  slug: ocean-io-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.29
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 57.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ocean-io/ocean-io-2026-06-20T190601.png
security:
- kind: authentication
  name: Ocean.io Authentication
  slug: ocean-io-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Ocean.io Domain Security
  slug: ocean-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ocean.io Trust Center
  slug: ocean-io-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Build a lookalike company segment from seed customers
  slug: ocean-io-build-lookalike-company-segment
  url: https://artifacts.apis.io/ocean-io/skills/ocean-io-build-lookalike-company-segment.md
- name: Enrich CRM accounts in batch
  slug: ocean-io-enrich-crm-accounts
  url: https://artifacts.apis.io/ocean-io/skills/ocean-io-enrich-crm-accounts.md
- name: Find prospects at lookalike companies and reveal their emails
  slug: ocean-io-find-prospects-and-reveal-emails
  url: https://artifacts.apis.io/ocean-io/skills/ocean-io-find-prospects-and-reveal-emails.md
- name: Segment a customer list and score new accounts against it
  slug: ocean-io-segment-and-attribute-accounts
  url: https://artifacts.apis.io/ocean-io/skills/ocean-io-segment-and-attribute-accounts.md
slug: ocean-io
tags:
- Sales Intelligence
- B2B
- Data Enrichment
- Lookalike
- Account Based Marketing
- Prospecting
- Company Data
- People Data
- Contact Data
- Segmentation
- Go-To-Market
- MCP
website: https://ocean.io/
---

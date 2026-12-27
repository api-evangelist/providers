---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LLCDrop Agentic Access
  operation_count: 30
  slug: llcdrop-agentic-access
  summary_line: 30 operations
api_count: 1
apis:
- baseURL: https://api.llcdrop.com
  baseurl_source: declared
  description: The Account API from LLCDrop — 1 operation(s) for account.
  name: LLCDrop Account API
  phrasing_intents:
  - id: me
    intent: Show my API key's scopes and limits
    question: Which scopes does my API key have?
  phrasing_ops: 1
  slug: llcdrop-account-api
- baseURL: https://api.llcdrop.com
  baseurl_source: declared
  description: The Businesses API from LLCDrop — 4 operation(s) for businesses.
  name: LLCDrop Businesses API
  phrasing_intents:
  - id: businessesList
    intent: Search Florida business filings
    question: How do I find every business filed in Miami between two dates?
  - id: businessByDocument
    intent: Look up a business by state document number
    question: How do I look up a business using its state document number?
  - id: businessById
    intent: Get a business by its LLCDrop id
    question: How do I get a business's registered agent and addresses by its LLCDrop id?
  - id: businessOfficers
    intent: List a business's officers
    question: Who are the officers and managers of a business?
  phrasing_ops: 4
  slug: llcdrop-businesses-api
- baseURL: https://api.llcdrop.com
  baseurl_source: declared
  description: The Counties and stats API from LLCDrop — 3 operation(s) for counties and stats.
  name: LLCDrop Counties and stats API
  phrasing_intents:
  - id: counties
    intent: Get new-filing counts for every Florida county
    question: How many new businesses formed in each Florida county this month?
  - id: county
    intent: Get new-filing counts for one Florida county
    question: How many new businesses formed in Broward County this month?
  - id: stats
    intent: Get statewide new-filing totals and trends
    question: What are the total new-filing counts for Florida this month?
  phrasing_ops: 3
  slug: llcdrop-counties-and-stats-api
- baseURL: https://api.llcdrop.com
  baseurl_source: declared
  description: The Datasets API from LLCDrop — 14 operation(s) for datasets.
  name: LLCDrop Datasets API
  phrasing_intents:
  - id: websitesSearch
    intent: Search businesses by website status
    question: Which Florida businesses have a live website versus a parked or no-DNS site?
  - id: websitesByEntity
    intent: Get a business's website rows
    question: What websites are listed for a specific business?
  - id: propertySalesSearch
    intent: Search property sales
    question: Which properties sold in Broward County in 2023?
  - id: propertySalesByEntity
    intent: Get a business's property sales
    question: What property sales are recorded for one business?
  - id: propertyTransfersSearch
    intent: Search deeds and mortgages
    question: Which deeds or mortgages were recorded in Broward County?
  - id: propertyTransfersByEntity
    intent: Get a business's deeds and mortgages
    question: What deeds or mortgages are recorded for one business?
  - id: workforceSearch
    intent: Search workforce plan participants
    question: Which businesses have the most employee-benefit plan participants?
  - id: workforceByEntity
    intent: Get a business's workforce plan rows
    question: How many people does one business employ, as a proxy from plan participants?
  phrasing_ops: 14
  slug: llcdrop-datasets-api
- baseURL: https://api.llcdrop.com
  baseurl_source: declared
  description: The Filings API from LLCDrop — 2 operation(s) for filings.
  name: LLCDrop Filings API
  phrasing_intents:
  - id: dailyIndex
    intent: Count businesses filed each day
    question: How many businesses filed in Florida each day over the last few weeks?
  - id: dailyFilings
    intent: List businesses that filed on a day
    question: Which businesses filed in Florida on a given day?
  phrasing_ops: 2
  slug: llcdrop-filings-api
- baseURL: https://api.llcdrop.com
  baseurl_source: declared
  description: The Parcels API from LLCDrop — 4 operation(s) for parcels.
  name: LLCDrop Parcels API
  phrasing_intents:
  - id: businessParcels
    intent: List parcels owned by a business
    question: Which parcels does a Sunbiz entity own?
  - id: parcelsList
    intent: Find parcels by address or owner name
    question: Which homes are on a given street in Florida?
  - id: parcelByKey
    intent: Look up one parcel by key
    question: How do I look up a single parcel by its county and parcel id?
  - id: leadEnrich
    intent: Enrich a lead with parcels and companies
    question: Can I get every parcel a lead owns, plus their companies, in one call?
  phrasing_ops: 4
  slug: llcdrop-parcels-api
- baseURL: https://api.llcdrop.com
  baseurl_source: declared
  description: The Reference lists API from LLCDrop — 2 operation(s) for reference lists.
  name: LLCDrop Reference lists API
  phrasing_intents:
  - id: industries
    intent: List Florida business industry sectors and types
    question: Which industry sectors and types can I filter Florida businesses by?
  - id: entityTypes
    intent: List Florida business entity types
    question: What entity types can I filter Florida businesses by?
  phrasing_ops: 2
  slug: llcdrop-reference-lists-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/llcdrop/capabilities/llcdrop-capability-edges.yml
  title: LLCDrop Business Capability Map
  type: CapabilityMap
  url: capabilities/llcdrop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/llcdrop/agentic-access/llcdrop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llcdrop-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/llcdrop/rate-limits/llcdrop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/llcdrop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/llcdrop/plans/llcdrop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llcdrop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/llcdrop/rules/llcdrop-rules.yml
  title: ''
  type: Spectral
  url: rules/llcdrop-rules.yml
- group: design
  href: https://artifacts.apis.io/llcdrop/vocabulary/llcdrop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llcdrop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/llcdrop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/llcdrop/conventions/llcdrop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/llcdrop-conventions.yml
- group: auth
  href: https://artifacts.apis.io/llcdrop/authentication/llcdrop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llcdrop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/llcdrop/scopes/llcdrop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/llcdrop-scopes.yml
- group: design
  href: https://artifacts.apis.io/llcdrop/errors/llcdrop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/llcdrop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/llcdrop/conformance/llcdrop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/llcdrop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/llcdrop/llms/llcdrop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llcdrop-llms.txt
- group: build
  href: https://artifacts.apis.io/llcdrop/mcp/llcdrop-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/llcdrop-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/llcdrop/mcp/llcdrop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/llcdrop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/llcdrop/well-known/llcdrop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/llcdrop-well-known.yml
- group: other
  href: https://artifacts.apis.io/llcdrop/hosts/llcdrop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llcdrop-hosts.yml
- group: other
  href: https://artifacts.apis.io/llcdrop/vendors/llcdrop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llcdrop-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eliran-cuantolabs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.llcdrop.com</code
- group: auth
  href: https://artifacts.apis.io/llcdrop/security/llcdrop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llcdrop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llcdrop.com
- group: docs
  title: ''
  type: Documentation
  url: https://llcdrop.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://llcdrop.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://llcdrop.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://llcdrop.com/marketing/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://llcdrop.com/marketing/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llcdrop.com/marketing/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llcdrop.com/marketing/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/llcdrop/terms/llcdrop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/llcdrop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/llcdrop/privacy/llcdrop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/llcdrop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/llcdrop/eligibility/llcdrop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/llcdrop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/llcdrop/ai-preferences/llcdrop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/llcdrop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/llcdrop/data-license/llcdrop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/llcdrop-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.llcdrop.com/openapi.json
  - status: 401
    url: https://api.llcdrop.com/mcp
  - status: 403
    url: https://llcdrop.com/api/mcp
  - status: 403
    url: https://app.llcdrop.com/api/mcp
  - status: 200
    url: https://llcdrop.com
  reason: partner-login
  state: gated
created: '2026-10-30'
description: LLCDrop provides real-time access to newly filed Florida business records, offering searchable data on owners, contact information, and business details the day they are filed. Users can search by name, trade, city, or ZIP, and obtain leads for outreach via email or postcard. The platform includes tiered credit plans, API and MCP access for developers, and integrates with CRM tools. It serves marketers, insurers, accountants, and other professionals targeting new Florida businesses.
finops:
- has_sources: true
  method: derived
  name: LLCDrop Finops
  primary_unit: ''
  service_category: ''
  slug: llcdrop-finops
  template: true
image: https://llcdrop.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at api.llcdrop.com.
  name: LLCDrop MCP Server
  slug: llcdrop-mcp-yml
modified: '2026-10-30'
name: LLCDrop
nav: Providers
network: true
overview: 'LLCDrop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Businesses API, Counties and stats API, and 4 more. Tagged areas include Lead Generation, Business Data, Marketing, and Real Estate.


  The LLCDrop catalog on APIs.io includes 1 Spectral governance ruleset.


  LLCDrop''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 28 more developer resources.'
plans:
- name: LLCDrop Plans Pricing
  plan_count: 4
  slug: llcdrop-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 12
  name: LLCDrop Rate Limits
  slug: llcdrop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: LLCDrop API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: llcdrop-rules
scopes:
- name: LLCDrop Scopes
  scope_count: 1
  slug: llcdrop-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 53.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.7
  coverage:
    artifact_dirs: 37
    catalog_earned: 61.8
    catalog_earned_first_party: 24.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 55.1
    developer_ergonomics: 55.1
    discoverability: 66.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/llcdrop/llcdrop-2026-11-03T134944.png
security:
- kind: authentication
  name: LLCDrop Authentication
  slug: llcdrop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LLCDrop Domain Security
  slug: llcdrop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: businesses-search
  slug: llcdrop-businesses-search
  url: https://artifacts.apis.io/llcdrop/skills/llcdrop-businesses-search.md
slug: llcdrop
tags:
- Lead Generation
- Business Data
- Marketing
- Real Estate
website: https://llcdrop.com
---

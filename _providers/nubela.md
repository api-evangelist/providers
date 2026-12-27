---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Nubela Agentic Access
  operation_count: 29
  slug: nubela-agentic-access
  summary_line: 29 operations · 6 acting
api_count: 1
apis:
- baseURL: https://nubela.co
  baseurl_source: declared
  description: 'Look up a company by website: details, executives, financials, employee count, recent updates, funding history and logo. It also resolves a company name to its website and searches companies by indust'
  name: NinjaPear Company API
  slug: nubela-company-api
- baseURL: https://nubela.co
  baseurl_source: declared
  description: Find the direct competitors of a company, with the reason each one competes, based on organic keyword overlap and product comparison.
  name: NinjaPear Competitor API
  slug: nubela-competitor-api
- baseURL: https://nubela.co
  baseurl_source: declared
  description: List the probable customers, investors, and partners or platforms of a company, grouped by relationship type.
  name: NinjaPear Customer API
  slug: nubela-customer-api
- baseURL: https://nubela.co
  baseurl_source: declared
  description: Enrich a professional profile with work history and education, search a company's employees by role, find people in the same role at competing companies, and look up a work email.
  name: NinjaPear Employee API
  slug: nubela-employee-api
- baseURL: https://nubela.co
  baseurl_source: declared
  description: List the products a company sells, search products by meaning, category, integration, platform and pricing, and fetch the full record of one product.
  name: NinjaPear Product API
  slug: nubela-product-api
- baseURL: https://nubela.co
  baseurl_source: declared
  description: Create feeds that watch companies for new blog posts, website changes, X posts and YouTube videos, and read the updates as RSS or JSON Feed.
  name: NinjaPear Monitor API
  slug: nubela-monitor-api
- baseURL: https://nubela.co
  baseurl_source: declared
  description: Check whether an email address is disposable or belongs to a free email provider. This endpoint uses no credits.
  name: NinjaPear Contact API
  slug: nubela-contact-api
- baseURL: https://nubela.co
  baseurl_source: declared
  description: Read the remaining credit balance of a NinjaPear account. This endpoint uses no credits.
  name: NinjaPear Meta API
  slug: nubela-meta-api
artifact_total: 42
common:
- group: agent
  href: https://artifacts.apis.io/nubela/agentic-access/nubela-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nubela-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nubela/rate-limits/nubela-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nubela-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nubela/plans/nubela-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nubela-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nubela/rules/nubela-rules.yml
  title: ''
  type: Spectral
  url: rules/nubela-rules.yml
- group: design
  href: https://artifacts.apis.io/nubela/json-ld/nubela-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nubela-context.jsonld
- group: design
  href: https://artifacts.apis.io/nubela/vocabulary/nubela-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nubela-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nubela/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nubela/data-model/nubela-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nubela-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nubela/changelog/nubela-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nubela-changelog.yml
- group: design
  href: https://artifacts.apis.io/nubela/conventions/nubela-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nubela-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nubela/authentication/nubela-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nubela-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://nubela.co/docs#backward-compatibility-guarantee
- group: design
  href: https://artifacts.apis.io/nubela/lifecycle/nubela-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nubela-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nubela/errors/nubela-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nubela-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nubela/conformance/nubela-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nubela-conformance.yml
- group: other
  href: https://artifacts.apis.io/nubela/overlays/nubela-company-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nubela-company-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nubela/llms/nubela-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nubela-llms.txt
- group: build
  href: https://artifacts.apis.io/nubela/mcp/nubela-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nubela-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nubela/mcp/nubela-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nubela-mcp.yml
- group: other
  href: https://artifacts.apis.io/nubela/hosts/nubela-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nubela-hosts.yml
- group: build
  href: https://artifacts.apis.io/nubela/integrations/nubela-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nubela-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nubela/vendors/nubela-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nubela-vendors.yml
- group: build
  href: https://artifacts.apis.io/nubela/packages/nubela-packages.yml
  title: ''
  type: SDKs
  url: packages/nubela-packages.yml
- group: build
  href: https://artifacts.apis.io/nubela/packages/nubela-packages.yml
  title: ''
  type: Packages
  url: packages/nubela-packages.yml
- group: other
  href: https://artifacts.apis.io/nubela/capabilities/nubela-capability-edges.yml
  title: Nubela Business Capability Map
  type: X-CapabilityMap
  url: capabilities/nubela-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/nubela/security/nubela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nubela-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nubela.co/
- group: docs
  title: ''
  type: Documentation
  url: https://nubela.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nubela.co/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nubela.co/docs#authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://nubela.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://nubela.co/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://nubela.co/blog/tag/ninjapear/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NinjaPear
- group: start
  title: ''
  type: Login
  url: https://nubela.co/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://nubela.co/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nubela.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nubela.co/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://nubela.co/llms.txt
created: '2025-02-08'
description: Nubela is a Singapore company that runs NinjaPear, a competitive intelligence and B2B company data platform. The NinjaPear API returns company details, funding, employee counts, customers, investors, partners, competitors, products and professional profiles, and monitors companies for new blog posts, website changes and social updates. It is offered over REST and a hosted MCP server and billed in credits. Nubela shut down its earlier product, the Proxycurl API, in July 2025.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nubela.png
json_schemas:
- name: AddTargetRequest
  property_count: 3
  slug: nubela-add-target-request
- name: CompanyDetailsResponse
  property_count: 24
  slug: nubela-company-details-response
- name: CompanyFundingResponse
  property_count: 8
  slug: nubela-company-funding-response
- name: CompanySearchResponse
  property_count: 2
  slug: nubela-company-search-response
- name: CompanyUpdatesResponse
  property_count: 5
  slug: nubela-company-updates-response
- name: CompanyWebsiteResponse
  property_count: 1
  slug: nubela-company-website-response
- name: CompetitorListingResponse
  property_count: 1
  slug: nubela-competitor-listing-response
- name: CreateFeedRequest
  property_count: 3
  slug: nubela-create-feed-request
- name: CreditBalanceResponse
  property_count: 1
  slug: nubela-credit-balance-response
- name: CustomerListingResponse
  property_count: 4
  slug: nubela-customer-listing-response
- name: DisposableEmailResponse
  property_count: 3
  slug: nubela-disposable-email-response
- name: EmployeeCountResponse
  property_count: 1
  slug: nubela-employee-count-response
- name: EmployeeSearchResponse
  property_count: 1
  slug: nubela-employee-search-response
- name: Feed
  property_count: 9
  slug: nubela-feed
- name: MonitorJsonFeed
  property_count: 7
  slug: nubela-monitor-json-feed
- name: PersonProfileResponse
  property_count: 18
  slug: nubela-person-profile-response
- name: ProductDetailsResponse
  property_count: 14
  slug: nubela-product-details-response
- name: ProductListingResponse
  property_count: 5
  slug: nubela-product-listing-response
- name: ProductSearchResponse
  property_count: 2
  slug: nubela-product-search-response
- name: SimilarPeopleResponse
  property_count: 4
  slug: nubela-similar-people-response
- name: Target
  property_count: 10
  slug: nubela-target
- name: UpdateFeedRequest
  property_count: 4
  slug: nubela-update-feed-request
- name: WorkEmailResponse
  property_count: 1
  slug: nubela-work-email-response
jsonld:
- class_count: 48
  name: Nubela Context
  property_count: 155
  slug: nubela-context
layout: provider
mcp_servers:
- description: Remote MCP server at nubela.co over streamable HTTP requiring an API key; 29 tools listed.
  name: Nubela MCP Server
  slug: ninjapear
modified: '2026-12-25'
name: Nubela
nav: Providers
network: true
overview: 'Nubela publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including NinjaPear Company API, NinjaPear Competitor API, NinjaPear Customer API, and 5 more. Tagged areas include Companies, Company Data, Competitive Intelligence, Data, and Data Enrichment.


  The Nubela catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nubela''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: Nubela Plans Pricing
  plan_count: 10
  slug: nubela-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 6
  name: Nubela Rate Limits
  slug: nubela-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Nubela API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 9
  slug: nubela-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.74
  coverage:
    artifact_dirs: 35
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 34.4
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 83.5
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nubela/nubela-2026-06-20T190506.png
security:
- kind: authentication
  name: Nubela Authentication
  slug: nubela-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Nubela Domain Security
  slug: nubela-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ninjapear
  slug: ninjapear-skill
  url: https://artifacts.apis.io/nubela/skills/ninjapear-skill.md
- name: monitor-companies
  slug: nubela-monitor-companies
  url: https://artifacts.apis.io/nubela/skills/nubela-monitor-companies.md
- name: research-a-company
  slug: nubela-research-a-company
  url: https://artifacts.apis.io/nubela/skills/nubela-research-a-company.md
slug: nubela
tags:
- Companies
- Company Data
- Competitive Intelligence
- Data
- Data Enrichment
- Monitoring
- People
website: https://nubela.co/
---

---
access_model:
  confidence: high
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - https://docs.sumble.com/system-setup-and-configuration/pricing
  - https://docs.sumble.com/get-started/get-started-with-sumble
  trial: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Sumble Agentic Access
  operation_count: 26
  slug: sumble-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The contact-lists API from Sumble — 3 operation(s) for contact-lists.
  name: Sumble Contact Lists API
  phrasing_intents:
  - id: list_contact_lists__api_version__contact_lists_get
    intent: List contact lists
    question: Which contact lists have I created?
  - id: create_contact_list__api_version__contact_lists_post
    intent: Create a contact list
    question: How do I create a new contact list?
  - id: add_contacts_to_list__api_version__contact_lists__list_id__people_post
    intent: Add people to a contact list
    question: How do I add people to an existing contact list?
  - id: get_contact_list__api_version__contact_lists__list_id__get
    intent: Get a contact list
    question: What people are in a particular contact list?
  phrasing_ops: 4
  slug: sumble-contact-lists-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The jobs API from Sumble — 2 operation(s) for jobs.
  name: Sumble Jobs API
  phrasing_intents:
  - id: lookup_job_titles__api_version__jobs_title_lookup_post
    intent: Look up job titles to function and level
    question: What function and level does a given job title map to?
  - id: enrich_jobs_unified__api_version__jobs_post
    intent: Enrich job records
    question: How do I get enriched details for jobs I already have IDs for?
  phrasing_ops: 2
  slug: sumble-jobs-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The organization-lists API from Sumble — 5 operation(s) for organization-lists.
  name: Sumble Organization Lists API
  phrasing_intents:
  - id: list_organization_lists__api_version__organization_lists_get
    intent: List organization lists
    question: Which organization lists do I have?
  - id: create_organization_list__api_version__organization_lists_post
    intent: Create an organization list
    question: How do I create a new list of organizations?
  - id: get_organization_list__api_version__organization_lists__list_id__get
    intent: Get an organization list
    question: What are the details of one organization list?
  - id: set_organization_list_deleted__api_version__organization_lists__list_id__deleted_post
    intent: Soft-delete or restore an organization list
    question: How do I soft-delete an organization list?
  - id: add_organizations_to_list__api_version__organization_lists__list_id__organizations_post
    intent: Add organizations to a list
    question: How do I put more companies into one of my organization lists?
  - id: set_organization_list_signals__api_version__organization_lists__list_id__signals_post
    intent: Include or exclude an organization list from signals
    question: How do I stop my signals feed from including a list's accounts?
  phrasing_ops: 6
  slug: sumble-organization-lists-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The organizations API from Sumble — 3 operation(s) for organizations.
  name: Sumble Organizations API
  phrasing_intents:
  - id: enrich_organizations_unified__api_version__organizations_post
    intent: Resolve and enrich organizations
    question: How do I enrich a list of company profiles with people and revenue data?
  - id: get_intelligence_brief__api_version__organizations__organization_id__intelligence_brief_get
    intent: Get an organization's intelligence brief
    question: What does the intelligence brief say about a company?
  - id: get_organization_signals__api_version__organizations__organization_id__signals_get
    intent: Get an organization's signals
    question: What signals are showing up for a company?
  phrasing_ops: 3
  slug: sumble-organizations-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The people API from Sumble — 1 operation(s) for people.
  name: Sumble People API
  phrasing_intents:
  - id: enrich_people_unified__api_version__people_post
    intent: Find and enrich people
    question: How do I enrich a list of people by email or name?
  phrasing_ops: 1
  slug: sumble-people-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The projects API from Sumble — 1 operation(s) for projects.
  name: Sumble Projects API
  phrasing_intents:
  - id: lookup_projects__api_version__projects_lookup_post
    intent: Look up projects by name
    question: How do I find the project IDs for a list of project names?
  phrasing_ops: 1
  slug: sumble-projects-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The signals API from Sumble — 3 operation(s) for signals.
  name: Sumble Signals API
  phrasing_intents:
  - id: search_signals__api_version__signals_post
    intent: Search sales-relevant signals
    question: What has changed at a company that might make it a better sales prospect?
  - id: search_priority_signals__api_version__signals_priority_post
    intent: Search priority signals
    question: What are the most important signals in my account feed right now?
  - id: update_priority_signal_relevance__api_version__signals_priority__item_id__relevance_put
    intent: Mark a priority signal as relevant
    question: How do I tell Sumble which priority signals are relevant to me?
  phrasing_ops: 3
  slug: sumble-signals-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The support API from Sumble — 2 operation(s) for support.
  name: Sumble Support API
  phrasing_intents:
  - id: create_data_quality_report__api_version__support_data_quality_post
    intent: Report a data quality issue
    question: How do I report a bad data quality issue on Sumble?
  - id: create_support_request__api_version__support_post
    intent: Submit a general support request
    question: How do I open a general support request?
  phrasing_ops: 2
  slug: sumble-support-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The teams API from Sumble — 1 operation(s) for teams.
  name: Sumble Teams API
  phrasing_intents:
  - id: find_teams__api_version__teams_post
    intent: Get enriched team records
    question: How do I look up several teams by id and enrich each with its job count?
  phrasing_ops: 1
  slug: sumble-teams-api
- baseURL: https://api.sumble.com
  baseurl_source: declared
  description: The technologies API from Sumble — 3 operation(s) for technologies.
  name: Sumble Technologies API
  phrasing_intents:
  - id: get_technologies__api_version__technologies_find_post
    intent: Find technologies by name
    question: How do I find a technology by its name?
  - id: lookup_technologies__api_version__technologies_lookup_post
    intent: Look up technologies by name, slug or alias
    question: Can I look up a technology by its slug or alias?
  - id: lookup_technology_categories__api_version__technologies_categories_lookup_post
    intent: Look up technology categories by slug or name
    question: How do I find a technology category by its slug?
  phrasing_ops: 3
  slug: sumble-technologies-api
artifact_total: 91
collections:
- collection_type: open
  name: Sumble contact-lists API
  slug: open-sumble-contact-lists-api
- collection_type: open
  name: Sumble contact-lists jobs API
  slug: open-sumble-jobs-api
- collection_type: open
  name: Sumble contact-lists organization-lists API
  slug: open-sumble-organization-lists-api
- collection_type: open
  name: Sumble contact-lists organizations API
  slug: open-sumble-organizations-api
- collection_type: open
  name: Sumble contact-lists people API
  slug: open-sumble-people-api
- collection_type: open
  name: Sumble contact-lists projects API
  slug: open-sumble-projects-api
- collection_type: open
  name: Sumble contact-lists signals API
  slug: open-sumble-signals-api
- collection_type: open
  name: Sumble contact-lists support API
  slug: open-sumble-support-api
- collection_type: open
  name: Sumble contact-lists teams API
  slug: open-sumble-teams-api
- collection_type: open
  name: Sumble contact-lists technologies API
  slug: open-sumble-technologies-api
common:
- group: other
  href: https://artifacts.apis.io/sumble/capabilities/sumble-capability-edges.yml
  title: Sumble Business Capability Map
  type: CapabilityMap
  url: capabilities/sumble-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.sumble.com/rss/
- group: other
  href: https://artifacts.apis.io/sumble/overlays/sumble-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sumble-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sumble.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sumble.com/api/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.sumble.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sumble.com/get-started/get-started-with-sumble
- group: company
  title: ''
  type: Blog
  url: https://blog.sumble.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sumble.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sumble.com/signup
- group: start
  title: ''
  type: Login
  url: https://sumble.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:support@sumble.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sumble.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sumble.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://docs.sumble.com/trust-and-security/trust-and-security
- group: agent
  href: https://artifacts.apis.io/sumble/mcp/sumble-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sumble-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sumble/llms/sumble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumble-llms.txt
- group: agent
  href: https://artifacts.apis.io/sumble/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/sumble/authentication/sumble-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sumble-authentication.yml
- group: design
  href: https://artifacts.apis.io/sumble/conventions/sumble-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sumble-conventions.yml
- group: design
  href: https://artifacts.apis.io/sumble/errors/sumble-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sumble-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sumble/lifecycle/sumble-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sumble-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sumble/conformance/sumble-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sumble-conformance.yml
- group: design
  href: https://artifacts.apis.io/sumble/data-model/sumble-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sumble-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sumble/security/sumble-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sumble-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sumble/security/sumble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumble-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sumble/agentic-access/sumble-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sumble-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://sumble.com/
- group: agent
  href: https://artifacts.apis.io/sumble/llms/sumble-root-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumble-root-llms.txt
- group: build
  href: https://artifacts.apis.io/sumble/mcp/sumble-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sumble-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sumble/well-known/sumble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sumble-well-known.yml
- group: build
  href: https://artifacts.apis.io/sumble/packages/sumble-packages.yml
  title: ''
  type: Packages
  url: packages/sumble-packages.yml
- group: operate
  href: https://artifacts.apis.io/sumble/rate-limits/sumble-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sumble-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sumble/plans/sumble-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sumble-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/sumble/examples/sumble-examples.yml
  title: ''
  type: Examples
  url: examples/sumble-examples.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sumble.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sumble.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SumbleData
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/SumbleData/sumble-skills-public
- group: commercial
  href: https://artifacts.apis.io/sumble/terms/sumble-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sumble-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sumble/privacy/sumble-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sumble-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sumble/compliance/sumble-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sumble-compliance.yml
- group: other
  href: https://artifacts.apis.io/sumble/eligibility/sumble-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sumble-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sumble/ai-preferences/sumble-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sumble-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sumble/data-license/sumble-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sumble-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sumbledata/agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sumbledata/sumble-mcp
created: '2026-07-17'
description: Sumble provides account intelligence data that powers go-to-market work across the revenue org — sales, RevOps, marketing, and customer success. Its data captures the most detailed view of what companies use (technologies and projects), who works there (people, teams, job posts), and when they are ready to buy (signals). Sumble exposes this as a RESTful enrichment API (OpenAPI 3.1, bearer-token auth) plus a hosted MCP server, letting teams enrich CRM data, build lead-generation tools, and run market research programmatically. Surfaced as a portfolio company of Bloomberg Beta and enriched into the API Evangelist network from its public developer surface.
examples:
- key_count: 4
  name: Sumble V9 Contact Lists Get 200 Response Response
  slug: sumble-v9-contact-lists-get-200-response-response
- key_count: 5
  name: Sumble V9 Contact Lists List Id Get 200 Response Response
  slug: sumble-v9-contact-lists-list-id-get-200-response-response
- key_count: 2
  name: Sumble V9 Contact Lists List Id People Post 200 Response Response
  slug: sumble-v9-contact-lists-list-id-people-post-200-response-response
- key_count: 3
  name: Sumble V9 Contact Lists Post 200 Response Response
  slug: sumble-v9-contact-lists-post-200-response-response
- key_count: 6
  name: Sumble V9 Jobs Post 200 Filter Mode Response
  slug: sumble-v9-jobs-post-200-filter-mode-response
- key_count: 6
  name: Sumble V9 Jobs Post 200 List Mode Response
  slug: sumble-v9-jobs-post-200-list-mode-response
- key_count: 2
  name: Sumble V9 Jobs Request By Job Ids
  slug: sumble-v9-jobs-request-by-job-ids
- key_count: 3
  name: Sumble V9 Jobs Request By List All Attributes
  slug: sumble-v9-jobs-request-by-list-all-attributes
- key_count: 2
  name: Sumble V9 Jobs Request By Org Ids
  slug: sumble-v9-jobs-request-by-org-ids
- key_count: 3
  name: Sumble V9 Jobs Request By Query
  slug: sumble-v9-jobs-request-by-query
- key_count: 3
  name: Sumble V9 Jobs Request With Extracted Entities
  slug: sumble-v9-jobs-request-with-extracted-entities
- key_count: 5
  name: Sumble V9 Jobs Title Lookup Post 200 Response Response
  slug: sumble-v9-jobs-title-lookup-post-200-response-response
- key_count: 4
  name: Sumble V9 Organization Lists Get 200 Response Response
  slug: sumble-v9-organization-lists-get-200-response-response
- key_count: 2
  name: Sumble V9 Organization Lists List Id Deleted Post 200 Response Response
  slug: sumble-v9-organization-lists-list-id-deleted-post-200-response-response
- key_count: 5
  name: Sumble V9 Organization Lists List Id Get 200 Response Response
  slug: sumble-v9-organization-lists-list-id-get-200-response-response
- key_count: 3
  name: Sumble V9 Organization Lists List Id Organizations Post 200 Response Response
  slug: sumble-v9-organization-lists-list-id-organizations-post-200-response-response
- key_count: 2
  name: Sumble V9 Organization Lists List Id Signals Post 200 Response Response
  slug: sumble-v9-organization-lists-list-id-signals-post-200-response-response
- key_count: 2
  name: Sumble V9 Organization Lists Post 200 Response Response
  slug: sumble-v9-organization-lists-post-200-response-response
- key_count: 8
  name: Sumble V9 Organizations Organization Id Intelligence Brief Get 200 Response Response
  slug: sumble-v9-organizations-organization-id-intelligence-brief-get-200-response-response
- key_count: 4
  name: Sumble V9 Organizations Organization Id Intelligence Brief Get 202 Response Response
  slug: sumble-v9-organizations-organization-id-intelligence-brief-get-202-response-response
- key_count: 1
  name: Sumble V9 Organizations Organization Id Intelligence Brief Get 422 Response Response
  slug: sumble-v9-organizations-organization-id-intelligence-brief-get-422-response-response
- key_count: 4
  name: Sumble V9 Organizations Organization Id Signals Get 200 Response Response
  slug: sumble-v9-organizations-organization-id-signals-get-200-response-response
- key_count: 6
  name: Sumble V9 Organizations Post 200 Response Response
  slug: sumble-v9-organizations-post-200-response-response
- key_count: 6
  name: Sumble V9 Organizations Request By Filter Aq Concentration Sort
  slug: sumble-v9-organizations-request-by-filter-aq-concentration-sort
- key_count: 6
  name: Sumble V9 Organizations Request By Filter Concentration Sort
  slug: sumble-v9-organizations-request-by-filter-concentration-sort
- key_count: 5
  name: Sumble V9 Organizations Request By Filter
  slug: sumble-v9-organizations-request-by-filter
- key_count: 2
  name: Sumble V9 Organizations Request By Id
  slug: sumble-v9-organizations-request-by-id
- key_count: 2
  name: Sumble V9 Organizations Request By Name Url With Attrs
  slug: sumble-v9-organizations-request-by-name-url-with-attrs
- key_count: 6
  name: Sumble V9 People Post 200 Response Response
  slug: sumble-v9-people-post-200-response-response
- key_count: 3
  name: Sumble V9 People Request By List With Query
  slug: sumble-v9-people-request-by-list-with-query
- key_count: 2
  name: Sumble V9 People Request By Org Ids
  slug: sumble-v9-people-request-by-org-ids
- key_count: 4
  name: Sumble V9 People Request By Org Person Score
  slug: sumble-v9-people-request-by-org-person-score
- key_count: 2
  name: Sumble V9 People Request By People List
  slug: sumble-v9-people-request-by-people-list
- key_count: 1
  name: Sumble V9 People Request Poll
  slug: sumble-v9-people-request-poll
- key_count: 5
  name: Sumble V9 Projects Lookup Post 200 Response Response
  slug: sumble-v9-projects-lookup-post-200-response-response
- key_count: 1
  name: Sumble V9 Projects Lookup Request Filters
  slug: sumble-v9-projects-lookup-request-filters
- key_count: 4
  name: Sumble V9 Signals Post 200 Response Response
  slug: sumble-v9-signals-post-200-response-response
- key_count: 2
  name: Sumble V9 Signals Priority Item Id Relevance Put 200 Response Response
  slug: sumble-v9-signals-priority-item-id-relevance-put-200-response-response
- key_count: 0
  name: Sumble V9 Signals Priority Item Id Relevance Request Clear Feedback
  slug: sumble-v9-signals-priority-item-id-relevance-request-clear-feedback
- key_count: 1
  name: Sumble V9 Signals Priority Item Id Relevance Request Mark Relevant
  slug: sumble-v9-signals-priority-item-id-relevance-request-mark-relevant
- key_count: 4
  name: Sumble V9 Signals Priority Post 200 Response Response
  slug: sumble-v9-signals-priority-post-200-response-response
- key_count: 1
  name: Sumble V9 Signals Priority Request By Entity Ids
  slug: sumble-v9-signals-priority-request-by-entity-ids
- key_count: 1
  name: Sumble V9 Signals Request By Accounts
  slug: sumble-v9-signals-request-by-accounts
- key_count: 1
  name: Sumble V9 Signals Request By Job Function
  slug: sumble-v9-signals-request-by-job-function
- key_count: 1
  name: Sumble V9 Signals Request By Priority
  slug: sumble-v9-signals-request-by-priority
- key_count: 1
  name: Sumble V9 Signals Request By Technology
  slug: sumble-v9-signals-request-by-technology
- key_count: 5
  name: Sumble V9 Technologies Categories Lookup Post 200 Response Response
  slug: sumble-v9-technologies-categories-lookup-post-200-response-response
- key_count: 1
  name: Sumble V9 Technologies Categories Lookup Request Filters
  slug: sumble-v9-technologies-categories-lookup-request-filters
- key_count: 5
  name: Sumble V9 Technologies Find Post 200 Response Response
  slug: sumble-v9-technologies-find-post-200-response-response
- key_count: 1
  name: Sumble V9 Technologies Find Request Filters
  slug: sumble-v9-technologies-find-request-filters
- key_count: 5
  name: Sumble V9 Technologies Lookup Post 200 Response Response
  slug: sumble-v9-technologies-lookup-post-200-response-response
- key_count: 1
  name: Sumble V9 Technologies Lookup Request Filters
  slug: sumble-v9-technologies-lookup-request-filters
finops:
- has_sources: true
  method: derived
  name: Sumble Finops
  primary_unit: subscription
  service_category: ''
  slug: sumble-finops
  template: false
image: https://www.sumble.com/logo512
layout: provider
mcp_servers:
- description: Sumble's hosted remote MCP server. Ask questions in natural language and get back structured data about organizations, technologies, job postings, and people directly inside AI tools; the assistant ca
  name: Sumble MCP Server
  slug: sumble
modified: '2026-10-06'
name: Sumble
nav: Providers
network: true
overview: 'Sumble publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Contact Lists API, Jobs API, Organization Lists API, and 7 more. Tagged areas include Company, Account Intelligence, Sales Intelligence, Data Enrichment, and Go-To-Market.


  The Sumble catalog on APIs.io includes 1 Spectral governance ruleset.


  Sumble''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 40 more developer resources.'
plans:
- name: Sumble Plans Pricing
  plan_count: 3
  slug: sumble-plans-pricing
- name: Sumble Price Estimates
  plan_count: 0
  slug: sumble-price-estimates
random_paper: 8
rate_limits:
- limit_count: 1
  name: Sumble Rate Limits
  slug: sumble-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Sumble API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: sumble-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.38
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 62.3
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sumble/sumble-2026-08-17T082151.png
security:
- kind: authentication
  name: Sumble Authentication
  slug: sumble-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Sumble Domain Security
  slug: sumble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sumble Trust Center
  slug: sumble-trust-center
  summary_line: SOC 2, GDPR
skill_count: 9
skills:
- name: sumble-account-research
  slug: sumble-account-research
  url: https://artifacts.apis.io/sumble/skills/sumble-account-research.md
- name: sumble-account-scoring
  slug: sumble-account-scoring
  url: https://artifacts.apis.io/sumble/skills/sumble-account-scoring.md
- name: Build an account list and arm it with signals
  slug: sumble-build-account-list-with-signals
  url: https://artifacts.apis.io/sumble/skills/sumble-build-account-list-with-signals.md
- name: sumble-crm-cleaning
  slug: sumble-crm-cleaning
  url: https://artifacts.apis.io/sumble/skills/sumble-crm-cleaning.md
- name: Enrich and search organizations
  slug: sumble-enrich-organizations
  url: https://artifacts.apis.io/sumble/skills/sumble-enrich-organizations.md
- name: Find companies using a technology
  slug: sumble-find-technology-users
  url: https://artifacts.apis.io/sumble/skills/sumble-find-technology-users.md
- name: sumble-mcp
  slug: sumble-mcp
  url: https://artifacts.apis.io/sumble/skills/sumble-mcp.md
- name: sumble-people-scoring
  slug: sumble-people-scoring
  url: https://artifacts.apis.io/sumble/skills/sumble-people-scoring.md
- name: sumble-territory-planning
  slug: sumble-territory-planning
  url: https://artifacts.apis.io/sumble/skills/sumble-territory-planning.md
slug: sumble
tags:
- Company
- Account Intelligence
- Sales Intelligence
- Data Enrichment
- Go-To-Market
- Technographics
- People Data
- Job Posts
- Signals
- MCP
website: https://sumble.com/
---

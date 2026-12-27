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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: tender-agents-com Agentic Access
  operation_count: 45
  slug: tender-agents-com-agentic-access
  summary_line: 45 operations · 19 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://app.tender-agents.com
  baseurl_source: declared
  description: The agent-discovery API from tender-agents-com — 7 operation(s) for agent-discovery.
  name: tender-agents-com Agent Discovery API
  phrasing_intents:
  - id: agent_standard_api_standard_get
    intent: Get the agent standard
    question: What does the agent standard say?
  - id: glama_connector_claim__well_known_glama_json_get
    intent: Get the connector claim
    question: Where is the connector claim?
  - id: agent_card__well_known_agent_card_json_get
    intent: Get the agent card
    question: What does the agent card say?
  - id: llms_txt_llms_txt_get
    intent: Read the LLMs text file
    question: Which LLMs does the agent support?
  - id: mcp_server_json_server_json_get
    intent: Get the MCP server card
    question: What does the MCP server card say?
  - id: a2a_jsonrpc_api_a2a_post
    intent: Send an agent-to-agent JSON-RPC call
    question: How do I send an agent-to-agent JSON-RPC call?
  - id: mcp_server_card__well_known_mcp_server_card_json_get
    intent: Get the MCP server card
    question: Is there an MCP server card that tells me what tools a server offers?
  phrasing_ops: 7
  slug: tender-agents-com-agent-discovery-api
- baseURL: https://app.tender-agents.com
  baseurl_source: declared
  description: The erp-export API from tender-agents-com — 2 operation(s) for erp-export.
  name: tender-agents-com ERP Export API
  phrasing_intents:
  - id: export_tender_api_v1_pilot__profile_id___access_token__tenders__tender_id__export_get
    intent: Export a tender to a file
    question: How do I download a tender as a file for my ERP?
  - id: deliver_tender_to_erp_webhook_api_v1_pilot__profile_id___access_token__tenders__tender_id__erp_webhook_post
    intent: Send a tender to an ERP webhook
    question: How do I push a tender to my ERP through a webhook?
  phrasing_ops: 2
  slug: tender-agents-com-erp-export-api
- baseURL: https://app.tender-agents.com
  baseurl_source: declared
  description: The gaeb API from tender-agents-com — 2 operation(s) for gaeb.
  name: tender-agents-com Gaeb API
  phrasing_intents:
  - id: analyze_gaeb_upload_api_v1_pilot__profile_id___access_token__gaeb_analyze_post
    intent: Analyze a GAEB file upload
    question: How do I parse a GAEB file I uploaded to Tender Agents?
  - id: export_gaeb_upload_api_v1_pilot__profile_id___access_token__gaeb_export_post
    intent: Export an analyzed GAEB file
    question: How do I download the parsed output of a GAEB file?
  phrasing_ops: 2
  slug: tender-agents-com-gaeb-api
- baseURL: https://app.tender-agents.com
  baseurl_source: declared
  description: The keys API from tender-agents-com — 2 operation(s) for keys.
  name: tender-agents-com Keys API
  phrasing_intents:
  - id: list_api_keys_api_v1_me_keys_get
    intent: List my API keys
    question: Which API keys have I created?
  - id: create_api_key_api_v1_me_keys_post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: revoke_api_key_api_v1_me_keys__key_id__delete
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: tender-agents-com-keys-api
- baseURL: https://www.tender-agents.com
  baseurl_source: declared
  description: The mcp API from tender-agents-com — 2 operation(s) for mcp.
  name: tender-agents-com MCP API
  phrasing_intents:
  - id: mcp_endpoint_mcp_post
    intent: Connect to the MCP endpoint
    question: How do I connect to the MCP endpoint over MCP?
  - id: mcp_open_data_endpoint_mcp_open_data_post
    intent: Query open-data sources over MCP
    question: Which official data sources can I query through MCP open data?
  phrasing_ops: 2
  slug: tender-agents-com-mcp-api
- baseURL: https://app.tender-agents.com
  baseurl_source: declared
  description: The oauth API from tender-agents-com — 3 operation(s) for oauth.
  name: tender-agents-com OAuth API
  phrasing_intents:
  - id: token_oauth_token_post
    intent: Issue an access token
    question: How do I exchange a client credential for an access token?
  - id: authorization_server_metadata__well_known_oauth_authorization_server_get
    intent: Get OAuth authorization server metadata
    question: Where are the OAuth authorization server's endpoints?
  - id: protected_resource_metadata__well_known_oauth_protected_resource_get
    intent: Get OAuth protected resource metadata
    question: Which scopes does the protected resource require?
  phrasing_ops: 3
  slug: tender-agents-com-oauth-api
- baseURL: https://app.tender-agents.com
  baseurl_source: declared
  description: The profiles API from tender-agents-com — 8 operation(s) for profiles.
  name: tender-agents-com Profiles API
  phrasing_intents:
  - id: create_public_company_profile_api_v1_public_company_profiles_post
    intent: Create a public company profile
    question: How do I create a public company profile for a tender agent?
  - id: get_company_profile_api_v1_company_profiles__profile_id__get
    intent: Get a company profile
    question: Can I fetch a company profile by its ID?
  - id: export_public_company_profile_api_v1_public_company_profiles__profile_id__export_get
    intent: Export a public company profile
    question: Can I export a public company profile to a CSV for a given email?
  - id: delete_public_company_profile_api_v1_public_company_profiles__profile_id__delete
    intent: Delete a public company profile
    question: How do I delete a public company profile?
  - id: public_company_profile_matches_api_v1_public_company_profiles__profile_id__matches_get
    intent: List public matches for a company profile
    question: Which tenders match a public company profile?
  - id: protected_pilot_matches_api_v1_pilot__profile_id___access_token__matches_get
    intent: List pilot matches for a company profile
    question: Can I see pilot matches for a company profile with a pilot access token?
  - id: update_pilot_tender_state_api_v1_pilot__profile_id___access_token__tenders__tender_id__put
    intent: Update a pilot tender's state
    question: How do I mark a tender as won or lost in the pilot?
  - id: run_pilot_digest_api_v1_pilot__profile_id___access_token__digest_post
    intent: Run a pilot digest
    question: Can I trigger a pilot digest to preview tender matches?
  phrasing_ops: 8
  slug: tender-agents-com-profiles-api
- baseURL: https://www.tender-agents.com
  baseurl_source: declared
  description: The signup API from tender-agents-com — 2 operation(s) for signup.
  name: tender-agents-com Signup API
  phrasing_intents:
  - id: signup_api_v1_signup_post
    intent: Register for a free API key
    question: How do I get a free API key without a browser?
  - id: signupFree
    intent: Request pilot access
    question: How do I get pilot access to the API?
  phrasing_ops: 2
  slug: tender-agents-com-signup-api
- baseURL: https://www.tender-agents.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Source Status API from tender-agents-com — 1 operation(s) for source status.
  name: tender-agents-com Source Status API
  phrasing_intents:
  - id: sourceStatus
    intent: Check live source coverage and freshness
    question: Which sources are live right now and how fresh is their data?
  phrasing_ops: 1
  slug: tender-agents-com-source-status-api
- baseURL: https://app.tender-agents.com
  baseurl_source: declared
  description: The tenders API from tender-agents-com — 10 operation(s) for tenders.
  name: tender-agents-com Tenders API
  phrasing_intents:
  - id: health_api_v1_health_get
    intent: Check the service health
    question: Is the tender search service up right now?
  - id: source_status_api_v1_source_status_get
    intent: Check the data source status
    question: Which data sources feed the tender notices, and are they current?
  - id: cpv_list_api_v1_cpv_get
    intent: List CPV codes for a vertical
    question: What CPV codes are available for a given industry vertical?
  - id: public_countries_api_v1_public_countries_get
    intent: List countries with tender notices
    question: Which countries have public tender notices in the index?
  - id: watch_public_tender_documents_api_v1_public_tenders_document_watches_post
    intent: Watch public tender documents
    question: How do I get background refreshes of public tender documents?
  - id: public_tenders_api_v1_public_tenders_get
    intent: Search public tenders
    question: Can I search public tenders by keyword and country?
  - id: list_tenders_api_v1_tenders_get
    intent: List tenders from a source
    question: Can I list tenders from one data source?
  - id: fts_search_api_v1_tenders_search_get
    intent: Full-text search tenders
    question: How do I full-text search tenders with a keyword?
  phrasing_ops: 10
  slug: tender-agents-com-tenders-api
- baseURL: https://www.tender-agents.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Tenders Public API from tender-agents-com — 1 operation(s) for tenders public.
  name: tender-agents-com Tenders Public API
  phrasing_intents:
  - id: searchTenders
    intent: Search live public tenders
    question: Which public tenders are live in a given country?
  phrasing_ops: 1
  slug: tender-agents-com-tenders-public-api
- baseURL: https://app.tender-agents.com
  baseurl_source: declared
  description: The webhooks API from tender-agents-com — 2 operation(s) for webhooks.
  name: tender-agents-com Webhooks API
  phrasing_intents:
  - id: list_webhooks_api_v1_me_webhooks_get
    intent: List my webhook subscriptions
    question: Which webhook URLs am I subscribed to?
  - id: create_webhook_api_v1_me_webhooks_post
    intent: Subscribe a URL to tender leads
    question: How do I get a webhook sent to my server when new tender leads match my criteria?
  - id: delete_webhook_api_v1_me_webhooks__webhook_id__delete
    intent: Unsubscribe a webhook
    question: How do I stop a webhook from sending leads to my server?
  phrasing_ops: 3
  slug: tender-agents-com-webhooks-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/tender-agents-com/capabilities/tender-agents-com-capability-edges.yml
  title: tender-agents-com Business Capability Map
  type: CapabilityMap
  url: capabilities/tender-agents-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tender-agents-com/agentic-access/tender-agents-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tender-agents-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tender-agents-com/rate-limits/tender-agents-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tender-agents-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tender-agents-com/plans/tender-agents-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tender-agents-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tender-agents-com/rules/tender-agents-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tender-agents-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tender-agents-com/json-ld/tender-agents-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tender-agents-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tender-agents-com/vocabulary/tender-agents-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tender-agents-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tender-agents-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tender-agents-com/data-model/tender-agents-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tender-agents-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tender-agents-com/authentication/tender-agents-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tender-agents-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tender-agents-com/errors/tender-agents-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tender-agents-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tender-agents-com/conformance/tender-agents-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tender-agents-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tender-agents-com/llms/tender-agents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tender-agents-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tender-agents-com/a2a/tender-agents-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tender-agents-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tender-agents-com/well-known/tender-agents-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tender-agents-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tender-agents-com/hosts/tender-agents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tender-agents-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tender-agents-com/vendors/tender-agents-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tender-agents-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tender-agents-com/packages/tender-agents-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tender-agents-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tender-agents-com/packages/tender-agents-com-packages.yml
  title: ''
  type: Packages
  url: packages/tender-agents-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.tender-agents.com/status
- group: start
  title: ''
  type: Login
  url: https://www.tender-agents.com/login
- group: auth
  href: https://artifacts.apis.io/tender-agents-com/scopes/tender-agents-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tender-agents-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tender-agents-com/security/tender-agents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tender-agents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tender-agents.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tender-agents.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.tender-agents.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.tender-agents.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tender-agents.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tender-agents.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tender-agents.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tender-agents.com/privacy
- group: commercial
  href: https://artifacts.apis.io/tender-agents-com/terms/tender-agents-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tender-agents-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tender-agents-com/privacy/tender-agents-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tender-agents-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tender-agents-com/eligibility/tender-agents-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tender-agents-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tender-agents-com/ai-preferences/tender-agents-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tender-agents-com-ai-preferences.yml
created: '2026-10-31'
description: Tender Agents offers an API‑first platform that aggregates EU public procurement notices from the TED database across 27 member states. Users can search free previews of tenders, retrieve structured JSON, CSV or XLSX exports, and integrate with AI agents via a public JSON API, MCP endpoint, and A2A JSON‑RPC. Paid plans provide full access, pricing details are listed on the site, and the service supports German GAEB XML formats. The platform emphasizes transparency, open data, and detailed documentation for developers.
finops:
- has_sources: true
  method: derived
  name: tender-agents-com Finops
  primary_unit: ''
  service_category: ''
  slug: tender-agents-com-finops
  template: true
image: https://www.tender-agents.com/og-image.png
json_schemas:
- name: ApiKeyCreateIn
  property_count: 1
  slug: tender-agents-com-api-key-create-in
- name: ApiKeyCreateOut
  property_count: 7
  slug: tender-agents-com-api-key-create-out
- name: ApiKeyOut
  property_count: 6
  slug: tender-agents-com-api-key-out
- name: Body_analyze_gaeb_upload_api_v1_pilot__profile_id___access_token__gaeb_analyze_post
  property_count: 1
  slug: tender-agents-com-body-analyze-gaeb-upload-api-v1-pilot-profile-id-access-token-gaeb-analyze-post
- name: Body_export_gaeb_upload_api_v1_pilot__profile_id___access_token__gaeb_export_post
  property_count: 1
  slug: tender-agents-com-body-export-gaeb-upload-api-v1-pilot-profile-id-access-token-gaeb-export-post
- name: Body_token_oauth_token_post
  property_count: 4
  slug: tender-agents-com-body-token-oauth-token-post
- name: CompanyProfileCreatedOut
  property_count: 42
  slug: tender-agents-com-company-profile-created-out
- name: CompanyProfileIn
  property_count: 36
  slug: tender-agents-com-company-profile-in
- name: CompanyProfileOut
  property_count: 40
  slug: tender-agents-com-company-profile-out
- name: CompanyTenderMatchOut
  property_count: 13
  slug: tender-agents-com-company-tender-match-out
- name: ERPWebhookResultOut
  property_count: 3
  slug: tender-agents-com-erpwebhook-result-out
- name: GaebAnalysisOut
  property_count: 8
  slug: tender-agents-com-gaeb-analysis-out
- name: PublicTenderOut
  property_count: 27
  slug: tender-agents-com-public-tender-out
- name: SignupIn
  property_count: 3
  slug: tender-agents-com-signup-in
- name: SignupOut
  property_count: 4
  slug: tender-agents-com-signup-out
- name: SourceStatus
  property_count: 6
  slug: tender-agents-com-source-status
- name: TenderOut
  property_count: 30
  slug: tender-agents-com-tender-out
- name: Tender
  property_count: 13
  slug: tender-agents-com-tender
- name: WebhookIn
  property_count: 5
  slug: tender-agents-com-webhook-in
- name: WebhookOut
  property_count: 9
  slug: tender-agents-com-webhook-out
jsonld:
- class_count: 33
  name: Tender Agents Com Context
  property_count: 166
  slug: tender-agents-com-context
layout: provider
modified: '2026-10-31'
name: tender-agents-com
nav: Providers
network: true
overview: 'tender-agents-com publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agent Discovery API, ERP Export API, Gaeb API, and 9 more. Tagged areas include EU, Procurement, Tenders, Artificial Intelligence, and Public Data.


  The tender-agents-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tender-agents-com''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 30 more developer resources.'
plans:
- name: tender-agents-com Plans Pricing
  plan_count: 4
  slug: tender-agents-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: tender-agents-com Rate Limits
  slug: tender-agents-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: tender-agents-com API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 4
  slug: tender-agents-com-rules
scopes:
- name: tender-agents-com Scopes
  scope_count: 4
  slug: tender-agents-com-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 13.3
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.18
  coverage:
    artifact_dirs: 38
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 57.1
    developer_ergonomics: 62.1
    discoverability: 78.6
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 36.4
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tender-agents-com/tender-agents-com-2026-11-03T144431.png
security:
- kind: authentication
  name: tender-agents-com Authentication
  slug: tender-agents-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tender-agents-com Domain Security
  slug: tender-agents-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: public-tenders-search
  slug: tender-agents-com-public-tenders-search
  url: https://artifacts.apis.io/tender-agents-com/skills/tender-agents-com-public-tenders-search.md
slug: tender-agents-com
tags:
- EU
- Procurement
- Tenders
- Artificial Intelligence
- Public Data
website: https://tender-agents.com/
---

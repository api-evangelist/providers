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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 4
  name: finedata-ai Agentic Access
  operation_count: 58
  slug: finedata-ai-agentic-access
  summary_line: 58 operations · 30 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: Create and manage API keys for programmatic access.
  name: finedata-ai API Keys API
  phrasing_intents:
  - id: create_api_key_api_v1_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: list_api_keys_api_v1_api_keys_get
    intent: List my API keys
    question: Which API keys have I created?
  - id: revoke_api_key_api_v1_api_keys__key_id__delete
    intent: Revoke an API key
    question: How do I permanently revoke an API key?
  phrasing_ops: 3
  slug: finedata-ai-api-keys-api
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: Submit long-running scrape jobs and retrieve results later. Supports webhooks and batch processing.
  name: finedata-ai Async Scraping API
  phrasing_intents:
  - id: create_async_job_api_v1_async_scrape_post
    intent: Submit a background scrape job
    question: How do I scrape a website in the background and get the job ID right away?
  - id: get_job_status_api_v1_async_jobs__job_id__get
    intent: Check a scrape job's status
    question: Has my background scrape job finished yet?
  - id: cancel_job_api_v1_async_jobs__job_id__delete
    intent: Cancel a pending scrape job
    question: Can I cancel a scrape job that is still pending?
  - id: list_jobs_api_v1_async_jobs_get
    intent: List async scraping jobs
    question: Which long-running scraping jobs do I have running in Finedata?
  - id: get_job_stats_api_v1_async_stats_get
    intent: Get aggregate scrape job counts
    question: How many of my scrape jobs are pending, processing, completed or failed?
  - id: create_batch_job_api_v1_async_batch_post
    intent: Submit a batch of parallel scrapes
    question: Can I scrape up to 100 URLs at once in parallel?
  - id: get_batch_status_api_v1_async_batch__batch_id__get
    intent: Check a batch of scrapes
    question: How far along is my batch of parallel scrapes?
  phrasing_ops: 7
  slug: finedata-ai-async-scraping-api
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: The Google SERP API from finedata-ai — 1 operation(s) for google serp.
  name: finedata-ai Google SERP API
  phrasing_intents:
  - id: serp_endpoint_api_v1_serp_post
    intent: Run a Google search and return structured results
    question: How do I get Google search results as structured JSON?
  phrasing_ops: 1
  slug: finedata-ai-google-serp-api
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: The OAuth API from finedata-ai — 7 operation(s) for oauth.
  name: finedata-ai OAuth API
  phrasing_intents:
  - id: authorization_server_metadata__well_known_oauth_authorization_server_get
    intent: Get the OAuth authorization server metadata
    question: Where are the OAuth authorization server metadata published?
  - id: jwks__well_known_jwks_json_get
    intent: Get the JWKS for verifying tokens
    question: Where do I get the public keys to verify OAuth tokens?
  - id: register_client_oauth_register_post
    intent: Register an OAuth client
    question: How do I register an OAuth client with the authorization server?
  - id: authorize_oauth_authorize_get
    intent: Start the OAuth authorization flow
    question: How do I send a user to the authorization server to grant access?
  - id: consent_approve_oauth_consent_approve_post
    intent: Approve an OAuth consent request
    question: How does the logged-in user approve an OAuth client's access?
  - id: token_oauth_token_post
    intent: Exchange an authorization code for tokens
    question: How do I exchange an authorization code for an access token?
  - id: revoke_token_oauth_revoke_post
    intent: Revoke a refresh token
    question: How do I revoke a refresh token so it can't be used again?
  phrasing_ops: 7
  slug: finedata-ai-oauth-api
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: Available subscription plans and pricing.
  name: finedata-ai Plans API
  phrasing_intents:
  - id: get_plans_api_v1_plans_get
    intent: List subscription plans
    question: What subscription plans are available and how much do they cost?
  phrasing_ops: 1
  slug: finedata-ai-plans-api
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: 'Bring Your Own Proxy — save encrypted proxy lists and reference them by `proxy_profile_id` in scrape requests. **Requirements:** `team_s` plan or higher (or admin `allow_byop` override). **Pricing:** '
  name: finedata-ai Proxy Profiles (BYOP) API
  phrasing_intents:
  - id: create_profile_api_v1_proxy_profiles_post
    intent: Create an encrypted proxy profile
    question: How do I create an encrypted proxy profile?
  - id: list_profiles_api_v1_proxy_profiles_get
    intent: List my encrypted proxy profiles
    question: Which encrypted proxy profiles have I set up?
  - id: get_profile_api_v1_proxy_profiles__profile_id__get
    intent: Get a proxy profile's metadata
    question: What proxies are in a given profile?
  - id: update_profile_api_v1_proxy_profiles__profile_id__put
    intent: Update a proxy profile
    question: How do I change the proxies in an existing profile?
  - id: delete_profile_api_v1_proxy_profiles__profile_id__delete
    intent: Delete a proxy profile
    question: How do I permanently delete a proxy profile?
  - id: test_profile_api_v1_proxy_profiles__profile_id__test_post
    intent: Health-check a proxy profile
    question: How do I check that each proxy in a profile works?
  phrasing_ops: 6
  slug: finedata-ai-proxy-profiles-byop-api
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: Current user profile and account information.
  name: finedata-ai User API
  phrasing_intents:
  - id: get_current_user_info_api_v1_me_get
    intent: Get my account profile
    question: Which plan am I on and when does it renew?
  - id: get_usage_api_v1_usage_get
    intent: Check my token balance and usage
    question: How many tokens have I used this billing period?
  phrasing_ops: 2
  slug: finedata-ai-user-api
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: The User Statistics API from finedata-ai — 1 operation(s) for user statistics.
  name: finedata-ai User Statistics API
  phrasing_intents:
  - id: get_user_stats_api_v1_user_stats_get
    intent: Get user statistics for a date range
    question: How many users did I onboard last month?
  phrasing_ops: 1
  slug: finedata-ai-user-statistics-api
- baseURL: https://api.finedata.ai
  baseurl_source: declared
  description: Core endpoint. Scrape any URL with antibot bypass, JS rendering, and proxy rotation.
  name: finedata-ai Web Scraping API
  phrasing_intents:
  - id: scrape_endpoint_api_v1_scrape_post
    intent: Scrape a web page and return its HTML
    question: How do I get the rendered HTML of a JavaScript-heavy page?
  phrasing_ops: 1
  slug: finedata-ai-web-scraping-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/finedata-ai/capabilities/finedata-ai-capability-edges.yml
  title: finedata-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/finedata-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/finedata-ai/well-known/finedata-ai-modelcontextprotocol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finedata-ai-modelcontextprotocol-security.txt
- group: agent
  href: https://artifacts.apis.io/finedata-ai/agentic-access/finedata-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finedata-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/finedata-ai/rate-limits/finedata-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finedata-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/finedata-ai/rules/finedata-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/finedata-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/finedata-ai/json-ld/finedata-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finedata-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/finedata-ai/vocabulary/finedata-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finedata-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finedata-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finedata-ai/data-model/finedata-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finedata-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/finedata-ai/changelog/finedata-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finedata-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://finedata.ai/legal/security/
- group: auth
  href: https://artifacts.apis.io/finedata-ai/authentication/finedata-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finedata-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/finedata-ai/errors/finedata-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finedata-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finedata-ai/conformance/finedata-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finedata-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finedata-ai/llms/finedata-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finedata-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/finedata-ai/a2a/finedata-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/finedata-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/finedata-ai/mcp/finedata-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/finedata-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/finedata-ai/mcp/finedata-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finedata-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finedata-ai/well-known/finedata-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finedata-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/finedata-ai/hosts/finedata-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finedata-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/finedata-ai/vendors/finedata-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finedata-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://finedata.ai/status/
- group: auth
  title: ''
  type: Security
  url: https://finedata.ai/legal/security/
- group: start
  title: ''
  type: Login
  url: https://finedata.ai/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://finedata.ai/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.finedata.ai</code
- group: auth
  href: https://artifacts.apis.io/finedata-ai/security/finedata-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finedata-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finedata-ai/security/finedata-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finedata-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finedata-ai/security/finedata-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finedata-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finedata.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://finedata.ai/docs/
- group: company
  title: ''
  type: Blog
  url: https://finedata.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://finedata.ai/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://finedata.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finedata.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finedata.ai/legal/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quality-network
- group: start
  title: ''
  type: GettingStarted
  url: https://finedata.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.finedata.ai/openapi.json
- group: commercial
  href: https://artifacts.apis.io/finedata-ai/terms/finedata-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finedata-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finedata-ai/privacy/finedata-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finedata-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finedata-ai/compliance/finedata-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/finedata-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/finedata-ai/eligibility/finedata-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finedata-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finedata-ai/ai-preferences/finedata-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finedata-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finedata-ai/data-license/finedata-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finedata-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://finedata.ai/.well-known/agent-skills/index.json
created: '2026-10-30'
description: FineData.ai provides an AI‑powered web scraping service that extracts structured data from any website. It offers anti‑bot bypass, full JavaScript rendering, CAPTCHA solving, residential proxies, and batch processing. Users obtain an API key and can POST to endpoints like /api/v1/scrape to retrieve HTML or markdown. The platform supports Model Context Protocol (MCP) for AI agents, token‑based pricing, and detailed documentation. Hosted at api.finedata.ai, it emphasizes privacy, scalability, and developer‑friendly tooling.
image: https://finedata.ai/logo-light.svg
json_schemas:
- name: AsyncJobStatusResponse
  property_count: 21
  slug: finedata-ai-async-job-status-response
- name: AsyncScrapeRequest
  property_count: 34
  slug: finedata-ai-async-scrape-request
- name: BatchJobStatusResponse
  property_count: 8
  slug: finedata-ai-batch-job-status-response
- name: Body_revoke_token_oauth_revoke_post
  property_count: 2
  slug: finedata-ai-body-revoke-token-oauth-revoke-post
- name: Body_token_oauth_token_post
  property_count: 8
  slug: finedata-ai-body-token-oauth-token-post
- name: ClientRegistrationRequest
  property_count: 5
  slug: finedata-ai-client-registration-request
- name: ConsentApproveRequest
  property_count: 6
  slug: finedata-ai-consent-approve-request
- name: ProxyProfileCreateRequest
  property_count: 4
  slug: finedata-ai-proxy-profile-create-request
- name: ProxyProfileListResponse
  property_count: 3
  slug: finedata-ai-proxy-profile-list-response
- name: ProxyProfileResponse
  property_count: 8
  slug: finedata-ai-proxy-profile-response
- name: ProxyProfileUpdateRequest
  property_count: 4
  slug: finedata-ai-proxy-profile-update-request
- name: ProxyTestResponse
  property_count: 5
  slug: finedata-ai-proxy-test-response
- name: PublicScrapeRequest
  property_count: 34
  slug: finedata-ai-public-scrape-request
- name: PublicScrapeResponse
  property_count: 10
  slug: finedata-ai-public-scrape-response
- name: SerpRequest
  property_count: 7
  slug: finedata-ai-serp-request
jsonld:
- class_count: 25
  name: Finedata Ai Context
  property_count: 129
  slug: finedata-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.finedata.ai requiring OAuth.
  name: finedata-ai MCP Server
  slug: finedata-ai-mcp-yml
modified: '2026-10-30'
name: finedata-ai
nav: Providers
network: true
overview: 'finedata-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including API Keys API, Async Scraping API, Google SERP API, and 6 more. Tagged areas include Company, Artificial Intelligence, Web Scraping, Data Extraction, and MCP.


  The finedata-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  finedata-ai''s developer surface includes changelog, authentication, documentation, engineering blog, support, pricing, getting-started guide, and 39 more developer resources.'
plans:
- name: finedata-ai Plans Pricing
  plan_count: 0
  slug: finedata-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: finedata-ai Rate Limits
  slug: finedata-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: finedata-ai API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 5
  slug: finedata-ai-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.97
  coverage:
    artifact_dirs: 46
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 57.4
    discoverability: 85.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finedata-ai/finedata-ai-2026-11-03T132027.png
security:
- kind: authentication
  name: finedata-ai Authentication
  slug: finedata-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: finedata-ai Domain Security
  slug: finedata-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: finedata-ai Vulnerability Disclosure
  slug: finedata-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: finedata-ai Trust Center
  slug: finedata-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: scrape-url
  slug: finedata-ai-scrape-url
  url: https://artifacts.apis.io/finedata-ai/skills/finedata-ai-scrape-url.md
slug: finedata-ai
tags:
- Company
- Artificial Intelligence
- Web Scraping
- Data Extraction
- MCP
- LLM
website: https://finedata.ai/
---

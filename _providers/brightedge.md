---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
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
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: BrightEdge Agentic Access
  operation_count: 26
  slug: brightedge-agentic-access
  summary_line: 26 operations · 5 acting
api_count: 1
apis:
- description: BrightEdge's hosted, remote Model Context Protocol server. An MCP client POSTs to https://mcp2.brightedge.com/mcp (or the SSE endpoint https://mcp2-sse.brightedge.com/sse) and, after an OAuth 2.0 auth
  name: BrightEdge MCP Server
  slug: brightedge-mcp-server
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The Auth API from BrightEdge — 3 operation(s) for auth.
  name: BrightEdge Auth API
  phrasing_intents:
  - id: auth_login_auth_login_get
    intent: Get a login URL for the MCP server
    question: How do I get a one-time login link for the MCP server?
  - id: auth_callback_auth_callback_get
    intent: Complete the MCP server login
    question: Where do I get my access token after logging in to the MCP server?
  - id: auth_refresh_auth_refresh_post
    intent: Refresh an MCP server access token
    question: How do I exchange a refresh token for a new MCP server access token?
  phrasing_ops: 3
  slug: brightedge-auth-api
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The Authorize API from BrightEdge — 2 operation(s) for authorize.
  name: BrightEdge Authorize API
  phrasing_intents:
  - id: authorize_proxy_authorize_get
    intent: Authorize the MCP server proxy
    question: How do I authorize the MCP server proxy?
  - id: authorize_proxy_tenant__slug__authorize_get
    intent: Authorize a tenant on the MCP server
    question: How do I authorize a specific tenant on the MCP server?
  phrasing_ops: 2
  slug: brightedge-authorize-api
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The Feedback API from BrightEdge — 4 operation(s) for feedback.
  name: BrightEdge Feedback API
  phrasing_intents:
  - id: feedback_style_feedback_style_css_get
    intent: Get the feedback widget style sheet
    question: Where is the CSS file for the feedback widget?
  - id: feedback_script_feedback_script_js_get
    intent: Get the feedback widget script
    question: Where is the JavaScript file for the feedback widget?
  - id: collect_feedback_feedback_get
    intent: Record a like or dislike on a tool response
    question: How do I record that a user liked or disliked a tool's output?
  - id: save_feedback_details_endpoint_feedback_details_post
    intent: Save feedback follow-up text
    question: Can I save the follow-up text a user typed after a dislike feedback?
  phrasing_ops: 4
  slug: brightedge-feedback-api
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The Oauth API from BrightEdge — 3 operation(s) for oauth.
  name: BrightEdge OAuth API
  phrasing_intents:
  - id: auth_login_oauth_login_get
    intent: Get a login URL for the OAuth flow
    question: How do I start the OAuth login to get an access token?
  - id: auth_callback_oauth_callback_get
    intent: Complete the OAuth login and get the token
    question: After I sign in, where do I get the access token?
  - id: auth_refresh_oauth_refresh_post
    intent: Exchange a refresh token for a new access token
    question: How do I get a fresh access token when the old one expires?
  phrasing_ops: 3
  slug: brightedge-oauth-api
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The Ping API from BrightEdge — 1 operation(s) for ping.
  name: BrightEdge Ping API
  phrasing_intents:
  - id: ping_ping_get
    intent: Ping the MCP server
    question: Is the MCP server up and responding?
  phrasing_ops: 1
  slug: brightedge-ping-api
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The Saml API from BrightEdge — 2 operation(s) for saml.
  name: BrightEdge SAML API
  phrasing_intents:
  - id: azure_oauth_login_saml_azure_login_get
    intent: Start the Azure AD SSO test flow
    question: How do I kick off the Azure AD SSO test flow manually?
  - id: azure_oauth_callback_saml_azure_callback_get
    intent: Complete the Azure AD SSO test callback
    question: How do I finish the Azure AD SSO test flow after logging in?
  phrasing_ops: 2
  slug: brightedge-saml-api
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The Sso API from BrightEdge — 2 operation(s) for sso.
  name: BrightEdge SSO API
  phrasing_intents:
  - id: sso_picker_sso_picker_get
    intent: Open the single sign-on picker
    question: How do I open the SSO picker to choose a login?
  - id: sso_picker_resolve_sso_picker_resolve_get
    intent: Resolve a single sign-on choice
    question: How do I confirm the account I chose in the SSO picker?
  phrasing_ops: 2
  slug: brightedge-sso-api
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The Token API from BrightEdge — 2 operation(s) for token.
  name: BrightEdge Token API
  phrasing_intents:
  - id: token_proxy_token_post
    intent: Get a token for the default tenant
    question: How do I get an access token for the default tenant?
  - id: token_proxy_tenant__slug__token_post
    intent: Get a token for a tenant
    question: How do I get a token scoped to a specific tenant?
  phrasing_ops: 2
  slug: brightedge-token-api
- baseURL: https://api.brightedge.com
  baseurl_source: declared
  description: The .well Known API from BrightEdge — 7 operation(s) for .well known.
  name: BrightEdge .well Known API
  phrasing_intents:
  - id: oidc_discovery__well_known_openid_configuration_get
    intent: Get the OpenID configuration
    question: Where are the OpenID discovery endpoints for my auth server?
  - id: oidc_discovery_path__well_known_openid_configuration__subpath__get
    intent: Get a subpath of the OpenID configuration
    question: Can I read a single subpath of the OpenID configuration?
  - id: oauth_protected_resource__well_known_oauth_protected_resource_get
    intent: Get the OAuth protected resource URL
    question: Where is the OAuth protected resource location for my auth server?
  - id: oauth_protected_resource_path__well_known_oauth_protected_resource__subpath__get
    intent: Get a subpath of the OAuth protected resource document
    question: Can I read a single subpath of the OAuth protected resource document?
  - id: oauth_authorization_server_metadata__well_known_oauth_authorization_server_get
    intent: Get the OAuth authorization server metadata
    question: Where are the OAuth authorization server metadata endpoints?
  - id: oauth_authorization_server_metadata_path__well_known_oauth_authorization_server__subpath__get
    intent: Get a subpath of the OAuth authorization server metadata
    question: Can I read a single subpath of the OAuth authorization server metadata?
  - id: openai_apps_challenge__well_known_openai_apps_challenge_get
    intent: Get the OpenAI apps challenge token
    question: Where do I get the challenge token for OpenAI apps?
  phrasing_ops: 7
  slug: brightedge-well-known-api
artifact_total: 69
collections:
- collection_type: open
  name: BrightEdge Platform accounts API
  slug: open-brightedge-accounts-api
- collection_type: open
  name: BrightEdge Platform accounts ai_catalyst API
  slug: open-brightedge-ai-catalyst-api
- collection_type: open
  name: BrightEdge Platform accounts autopilot API
  slug: open-brightedge-autopilot-api
- collection_type: open
  name: BrightEdge Platform accounts backlinks API
  slug: open-brightedge-backlinks-api
- collection_type: open
  name: BrightEdge Platform accounts be_local API
  slug: open-brightedge-be-local-api
- collection_type: open
  name: BrightEdge Platform accounts budd API
  slug: open-brightedge-budd-api
- collection_type: open
  name: BrightEdge Platform accounts bulk_export API
  slug: open-brightedge-bulk-export-api
- collection_type: open
  name: BrightEdge Platform accounts chrome_extension API
  slug: open-brightedge-chrome-extension-api
- collection_type: open
  name: BrightEdge Platform accounts Chrome Extension Keywords API
  slug: open-brightedge-chrome-extension-keywords-api
- collection_type: open
  name: BrightEdge Platform accounts Chrome Extension Overview API
  slug: open-brightedge-chrome-extension-overview-api
- collection_type: open
  name: BrightEdge Platform accounts chromeextension API
  slug: open-brightedge-chromeextension-api
- collection_type: open
  name: BrightEdge Platform accounts competitors API
  slug: open-brightedge-competitors-api
- collection_type: open
  name: BrightEdge Platform accounts core API
  slug: open-brightedge-core-api
- collection_type: open
  name: BrightEdge Platform accounts datacube_searchengines API
  slug: open-brightedge-datacube-searchengines-api
- collection_type: open
  name: BrightEdge Platform accounts dataset API
  slug: open-brightedge-dataset-api
- collection_type: open
  name: BrightEdge Platform accounts domains API
  slug: open-brightedge-domains-api
- collection_type: open
  name: BrightEdge Platform accounts instant API
  slug: open-brightedge-instant-api
- collection_type: open
  name: BrightEdge Platform accounts keywordgroups API
  slug: open-brightedge-keywordgroups-api
- collection_type: open
  name: BrightEdge Platform accounts keywords API
  slug: open-brightedge-keywords-api
- collection_type: open
  name: BrightEdge Platform accounts Latest5 API
  slug: open-brightedge-latest5-api
- collection_type: open
  name: BrightEdge Platform accounts legacy API
  slug: open-brightedge-legacy-api
- collection_type: open
  name: BrightEdge Platform accounts marketinsights API
  slug: open-brightedge-marketinsights-api
- collection_type: open
  name: BrightEdge Platform accounts marketo API
  slug: open-brightedge-marketo-api
- collection_type: open
  name: BrightEdge Platform accounts organizations API
  slug: open-brightedge-organizations-api
- collection_type: open
  name: BrightEdge Platform accounts paa per keyword API
  slug: open-brightedge-paa-per-keyword-api
- collection_type: open
  name: BrightEdge Platform accounts page cache API
  slug: open-brightedge-page-cache-api
- collection_type: open
  name: BrightEdge Platform accounts page crawl API
  slug: open-brightedge-page-crawl-api
- collection_type: open
  name: BrightEdge Platform accounts Pages API
  slug: open-brightedge-pages-api
- collection_type: open
  name: BrightEdge Platform accounts people_also_ask API
  slug: open-brightedge-people-also-ask-api
- collection_type: open
  name: BrightEdge Platform accounts ping API
  slug: open-brightedge-ping-api
- collection_type: open
  name: BrightEdge Platform accounts product_grid API
  slug: open-brightedge-product-grid-api
- collection_type: open
  name: BrightEdge Platform accounts qa API
  slug: open-brightedge-qa-api
- collection_type: open
  name: BrightEdge Platform accounts query API
  slug: open-brightedge-query-api
- collection_type: open
  name: BrightEdge Platform accounts recommendations API
  slug: open-brightedge-recommendations-api
- collection_type: open
  name: BrightEdge Platform accounts searchengines API
  slug: open-brightedge-searchengines-api
- collection_type: open
  name: BrightEdge Platform accounts Serp Features API
  slug: open-brightedge-serp-features-api
- collection_type: open
  name: BrightEdge Platform accounts time API
  slug: open-brightedge-time-api
- collection_type: open
  name: BrightEdge Platform accounts top keywords for a domain API
  slug: open-brightedge-top-keywords-for-a-domain-api
- collection_type: open
  name: BrightEdge Platform accounts top keywords per page API
  slug: open-brightedge-top-keywords-per-page-api
- collection_type: open
  name: BrightEdge Platform accounts top pages API
  slug: open-brightedge-top-pages-api
- collection_type: open
  name: BrightEdge Platform accounts user_settings API
  slug: open-brightedge-user-settings-api
- collection_type: open
  name: BrightEdge Platform accounts users API
  slug: open-brightedge-users-api
- collection_type: open
  name: BrightEdge Platform accounts web_vitals API
  slug: open-brightedge-web-vitals-api
- collection_type: open
  name: BrightEdge Platform accounts webhook API
  slug: open-brightedge-webhook-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.brightedge.com/rss.xml
- group: other
  href: https://artifacts.apis.io/brightedge/capabilities/brightedge-capability-edges.yml
  title: BrightEdge Business Capability Map
  type: CapabilityMap
  url: capabilities/brightedge-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/brightedge/skills/brightedge-bulk-export.md
  title: ''
  type: AgentSkill
  url: skills/brightedge-bulk-export.md
- group: agent
  href: https://artifacts.apis.io/brightedge/mcp/brightedge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brightedge-mcp.yml
- group: other
  href: https://artifacts.apis.io/brightedge/overlays/brightedge-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brightedge-platform-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/brightedge/security/brightedge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brightedge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brightedge/security/brightedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightedge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.brightedge.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.brightedge.com/portal
- group: docs
  title: ''
  type: Documentation
  url: https://api.brightedge.com/portal
- group: docs
  title: ''
  type: APIReference
  url: https://api.brightedge.com/portal
- group: start
  title: BrightEdge MCP setup guides (10 step-by-step platform walkthroughs)
  type: GettingStarted
  url: https://www.brightedge.com/brightedge-mcp
- group: agent
  title: BrightEdge MCP product page
  type: MCPServer
  url: https://www.brightedge.com/brightedge-mcp
- group: start
  title: ''
  type: SignUp
  url: https://www.brightedge.com/secure/login
- group: start
  title: ''
  type: Login
  url: https://www.brightedge.com/secure/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brightedge.com/products/product-pricing
- group: operate
  title: ''
  type: Support
  url: https://support.brightedge.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.brightedge.com/
- group: company
  title: ''
  type: Blog
  url: https://www.brightedge.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightedge.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightedge.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brightedge-seo
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.brightedge.com/resources/product-releases
- group: auth
  title: ''
  type: Compliance
  url: https://www.brightedge.com/trust
- group: agent
  href: https://artifacts.apis.io/brightedge/llms/brightedge-llms.txt
  title: BrightEdge llms.txt (provider-published, verbatim)
  type: LLMsTxt
  url: llms/brightedge-llms.txt
- group: agent
  href: https://artifacts.apis.io/brightedge/llms/brightedge-api-llms.txt
  title: BrightEdge API surface llms.txt (API Evangelist generated companion)
  type: LLMsTxt
  url: llms/brightedge-api-llms.txt
- group: build
  href: https://artifacts.apis.io/brightedge/mcp/brightedge-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/brightedge-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/brightedge/well-known/brightedge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brightedge-well-known.yml
- group: auth
  href: https://artifacts.apis.io/brightedge/authentication/brightedge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brightedge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brightedge/scopes/brightedge-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brightedge-scopes.yml
- group: design
  href: https://artifacts.apis.io/brightedge/conventions/brightedge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brightedge-conventions.yml
- group: design
  href: https://artifacts.apis.io/brightedge/errors/brightedge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brightedge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brightedge/lifecycle/brightedge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brightedge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brightedge/data-model/brightedge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brightedge-data-model.yml
- group: design
  href: https://artifacts.apis.io/brightedge/conformance/brightedge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brightedge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brightedge/agentic-access/brightedge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brightedge-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/brightedge/packages/brightedge-packages.yml
  title: ''
  type: Packages
  url: packages/brightedge-packages.yml
- group: commercial
  href: https://artifacts.apis.io/brightedge/plans/brightedge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brightedge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brightedge/rate-limits/brightedge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brightedge-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/brightedge/changelog/brightedge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brightedge-changelog.yml
- group: agent
  href: https://artifacts.apis.io/brightedge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/brightedge/skills/brightedge-connect-mcp.md
  title: ''
  type: AgentSkill
  url: skills/brightedge-connect-mcp.md
- group: agent
  href: https://artifacts.apis.io/brightedge/skills/brightedge-pull-keyword-rankings.md
  title: ''
  type: AgentSkill
  url: skills/brightedge-pull-keyword-rankings.md
- group: agent
  href: https://artifacts.apis.io/brightedge/skills/brightedge-query-datacube.md
  title: ''
  type: AgentSkill
  url: skills/brightedge-query-datacube.md
- group: commercial
  href: https://artifacts.apis.io/brightedge/terms/brightedge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightedge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightedge/privacy/brightedge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightedge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightedge/compliance/brightedge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brightedge-compliance.yml
- group: other
  href: https://artifacts.apis.io/brightedge/eligibility/brightedge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightedge-eligibility.yml
created: '2026-07-17'
description: BrightEdge is an enterprise SEO and content performance platform, founded in 2007 and headquartered in Silicon Valley, used by thousands of brands and a majority of the Fortune 100. Its products include the DataCube keyword and content data repository, ContentIQ site auditing, Autopilot, Copilot, and the DataMind AI engine plus AI Catalyst for generative-search visibility. The BrightEdge Platform API (v5.0) is a REST API published at api.brightedge.com that exposes accounts, keywords, keyword groups, competitors, domains, pages, backlinks, the DataCube dataset, recommendations, People-Also-Ask, SERP features, Core Web Vitals, bulk export, and user/organization management, so teams can integrate BrightEdge search and content intelligence into their own reporting, analytics, and data-warehouse workflows.
finops:
- has_sources: true
  method: derived
  name: BrightEdge Finops
  primary_unit: ''
  service_category: ''
  slug: brightedge-finops
  template: true
image: https://www.brightedge.com/themes/custom/brightedge/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp2.brightedge.com over HTTP.
  name: BrightEdge MCP Server
  slug: brightedge
- description: ''
  name: BrightEdge MCP product page
  slug: brightedge-mcp-product-page
modified: '2026-10-06'
name: BrightEdge
nav: Providers
network: true
overview: 'BrightEdge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, Authorize API, Feedback API, and 7 more. Tagged areas include Company, SEO, Search, Content, and Marketing.


  The BrightEdge catalog on APIs.io includes 1 Spectral governance ruleset.


  BrightEdge''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 41 more developer resources.'
plans:
- name: BrightEdge Plans Pricing
  plan_count: 0
  slug: brightedge-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: BrightEdge Rate Limits
  slug: brightedge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: BrightEdge API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 2
  slug: brightedge-rules
scopes:
- name: BrightEdge Scopes
  scope_count: 3
  slug: brightedge-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.5
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 46.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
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
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brightedge/brightedge-2026-07-25T203837.png
security:
- kind: authentication
  name: BrightEdge Authentication
  slug: brightedge-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: BrightEdge Domain Security
  slug: brightedge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BrightEdge Trust Center
  slug: brightedge-trust-center
  summary_line: SOC 2, ISO/IEC 27001:2022, ISO/IEC 27701:2019, ISO/IEC 42001:2023, GDPR, CCPA, EU-U.S. Data Privacy Framework
skill_count: 4
skills:
- name: Create and retrieve a bulk export job
  slug: brightedge-bulk-export
  url: https://artifacts.apis.io/brightedge/skills/brightedge-bulk-export.md
- name: Connect an agent to the BrightEdge MCP server
  slug: brightedge-connect-mcp
  url: https://artifacts.apis.io/brightedge/skills/brightedge-connect-mcp.md
- name: Pull keyword rankings for an account
  slug: brightedge-pull-keyword-rankings
  url: https://artifacts.apis.io/brightedge/skills/brightedge-pull-keyword-rankings.md
- name: Query the DataCube for top pages and keywords
  slug: brightedge-query-datacube
  url: https://artifacts.apis.io/brightedge/skills/brightedge-query-datacube.md
slug: brightedge
tags:
- Company
- SEO
- Search
- Content
- Marketing
- Analytics
- Keywords
- Enterprise
- AI Search
website: http://www.brightedge.com/
---

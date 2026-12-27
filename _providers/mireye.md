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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 3
  name: Mireye Agentic Access
  operation_count: 30
  slug: mireye-agentic-access
  summary_line: 30 operations · 21 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Ask API from Mireye — 2 operation(s) for ask.
  name: Mireye Ask API
  phrasing_intents:
  - id: ask_v1_ask_post
    intent: Answer a question about a US location
    question: What is the average temperature and soil type at a US address?
  - id: ask_stream_v1_ask_stream_post
    intent: Stream a location answer as it is synthesized
    question: Can I get a location answer as it's being generated?
  phrasing_ops: 2
  slug: mireye-ask-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Ask Site API from Mireye — 1 operation(s) for ask site.
  name: Mireye Ask Site API
  phrasing_intents:
  - id: ask_site_v1_ask_site_post
    intent: Answer a question about a registered site
    question: How do I answer a question about a registered site with its dossier?
  phrasing_ops: 1
  slug: mireye-ask-site-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Auth API from Mireye — 1 operation(s) for auth.
  name: Mireye Auth API
  phrasing_intents:
  - id: login_v1_auth_login_post
    intent: Log in to the auth service
    question: How do I authenticate with the Mireye Earth auth service?
  phrasing_ops: 1
  slug: mireye-auth-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Authorize API from Mireye — 1 operation(s) for authorize.
  name: Mireye Authorize API
  phrasing_intents:
  - id: authorize_authorize_get
    intent: Authorize the Mireye Earth API
    question: How do I get an authorization token for Mireye Earth?
  phrasing_ops: 1
  slug: mireye-authorize-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Feature Requests API from Mireye — 1 operation(s) for feature requests.
  name: Mireye Feature Requests API
  phrasing_intents:
  - id: create_feature_request_v1_feature_requests_post
    intent: Request a new feature
    question: How do I suggest a new feature to Mireye?
  phrasing_ops: 1
  slug: mireye-feature-requests-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Fetch API from Mireye — 1 operation(s) for fetch.
  name: Mireye Fetch API
  phrasing_intents:
  - id: fetch_v1_fetch_post
    intent: Get field values at a coordinate
    question: What values are recorded for a given latitude and longitude?
  phrasing_ops: 1
  slug: mireye-fetch-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Healthz API from Mireye — 1 operation(s) for healthz.
  name: Mireye Healthz API
  phrasing_intents:
  - id: healthz_healthz_get
    intent: Check the service health
    question: Is the Mireye service up right now?
  phrasing_ops: 1
  slug: mireye-healthz-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Mcp API from Mireye — 3 operation(s) for mcp.
  name: Mireye Mcp API
  phrasing_intents:
  - id: start_device_flow_v1_mcp_device_start_post
    intent: Start the device flow
    question: How do I begin the device flow for a new device?
  - id: poll_device_flow_v1_mcp_device_poll_post
    intent: Poll the device flow
    question: How do I check whether a device has been authorized yet?
  - id: approve_device_flow_v1_mcp_device_approve_post
    intent: Approve a device flow
    question: How do I approve a device code from the device flow?
  phrasing_ops: 3
  slug: mireye-mcp-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Meta API from Mireye — 1 operation(s) for meta.
  name: Mireye Meta API
  phrasing_intents:
  - id: meta_fields_v1_meta_fields_get
    intent: List the geospatial data field catalog
    question: What geospatial fields can I fetch for a US coordinate?
  phrasing_ops: 1
  slug: mireye-meta-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Readyz API from Mireye — 1 operation(s) for readyz.
  name: Mireye Readyz API
  phrasing_intents:
  - id: readyz_readyz_get
    intent: Check the Readyz service health
    question: Is the Readyz service up and responding?
  phrasing_ops: 1
  slug: mireye-readyz-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Register API from Mireye — 1 operation(s) for register.
  name: Mireye Register API
  phrasing_intents:
  - id: register_client_register_post
    intent: Register a client
    question: How do I register a new client with Mireye?
  phrasing_ops: 1
  slug: mireye-register-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Revoke API from Mireye — 1 operation(s) for revoke.
  name: Mireye Revoke API
  phrasing_intents:
  - id: revoke_revoke_post
    intent: Revoke a revoked record
    question: How do I undo a record I revoked?
  phrasing_ops: 1
  slug: mireye-revoke-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Sites API from Mireye — 2 operation(s) for sites.
  name: Mireye Sites API
  phrasing_intents:
  - id: register_site_v1_sites_post
    intent: Register a new site
    question: How do I bootstrap a new site from a polygon?
  - id: get_site_v1_sites__site_id__get
    intent: Get a registered site
    question: What does a registered site record contain?
  phrasing_ops: 2
  slug: mireye-sites-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Token API from Mireye — 1 operation(s) for token.
  name: Mireye Token API
  phrasing_intents:
  - id: token_token_post
    intent: Get a token for a location
    question: How do I get a token for a US address?
  phrasing_ops: 1
  slug: mireye-token-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Users API from Mireye — 5 operation(s) for users.
  name: Mireye Users API
  phrasing_intents:
  - id: me_v1_users_me_get
    intent: Get my user profile
    question: What organization and settings are on my Mireye account?
  - id: update_profile_v1_users_me_patch
    intent: Update my user profile
    question: How do I change the organization on my account?
  - id: update_settings_v1_users_me_settings_patch
    intent: Update my user settings
    question: How do I change my default latitude and longitude?
  - id: list_tokens_v1_users_me_tokens_get
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: create_token_v1_users_me_tokens_post
    intent: Create an API token
    question: How do I generate a new API token?
  - id: revoke_token_v1_users_me_tokens__token_id__delete
    intent: Revoke an API token
    question: How do I delete an API token?
  - id: reveal_token_v1_users_me_tokens__token_id__reveal_post
    intent: Show an API token's value
    question: How do I see the actual value of a token I created?
  phrasing_ops: 7
  slug: mireye-users-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The .well Known API from Mireye — 1 operation(s) for .well known.
  name: Mireye .well Known API
  phrasing_intents:
  - id: oauth_authorization_server_metadata__well_known_oauth_authorization_server_get
    intent: Get the OAuth authorization server metadata
    question: Where do I find the OAuth issuer and token endpoint URLs for Mireye?
  phrasing_ops: 1
  slug: mireye-well-known-api
- baseURL: https://api.mireye.com
  baseurl_source: declared
  description: The Oauth API from Mireye — 4 operation(s) for oauth.
  name: Mireye OAUTH API
  phrasing_intents:
  - id: register_client_v1_oauth_register_post
    intent: Register an OAuth client
    question: How do I register a client for OAuth authorization?
  - id: complete_authorization_v1_oauth_authorize_complete_post
    intent: Complete an OAuth authorization
    question: How do I finish the OAuth authorization flow?
  - id: token_v1_oauth_token_post
    intent: Exchange an authorization code for a token
    question: How do I get an access token from an authorization code?
  - id: revoke_v1_oauth_revoke_post
    intent: Revoke an OAuth token
    question: How do I revoke an access token?
  phrasing_ops: 4
  slug: mireye-oauth-api
artifact_total: 45
collections:
- collection_type: open
  name: Mireye Earth Ask API
  slug: open-mireye-ask-api
- collection_type: open
  name: Mireye Earth Ask Ask Site API
  slug: open-mireye-ask-site-api
- collection_type: open
  name: Mireye Earth Ask Auth API
  slug: open-mireye-auth-api
- collection_type: open
  name: Mireye Earth Ask Authorize API
  slug: open-mireye-authorize-api
- collection_type: open
  name: Mireye Earth Ask Feature Requests API
  slug: open-mireye-feature-requests-api
- collection_type: open
  name: Mireye Earth Ask Fetch API
  slug: open-mireye-fetch-api
- collection_type: open
  name: Mireye Earth Ask Healthz API
  slug: open-mireye-healthz-api
- collection_type: open
  name: Mireye Earth Ask Mcp API
  slug: open-mireye-mcp-api
- collection_type: open
  name: Mireye Earth Ask Meta API
  slug: open-mireye-meta-api
- collection_type: open
  name: Mireye Earth Ask Oauth API
  slug: open-mireye-oauth-api
- collection_type: open
  name: Mireye Earth Ask Readyz API
  slug: open-mireye-readyz-api
- collection_type: open
  name: Mireye Earth Ask Register API
  slug: open-mireye-register-api
- collection_type: open
  name: Mireye Earth Ask Revoke API
  slug: open-mireye-revoke-api
- collection_type: open
  name: Mireye Earth Ask Sites API
  slug: open-mireye-sites-api
- collection_type: open
  name: Mireye Earth Ask Token API
  slug: open-mireye-token-api
- collection_type: open
  name: Mireye Earth Ask Users API
  slug: open-mireye-users-api
- collection_type: open
  name: Mireye Earth Ask .well Known API
  slug: open-mireye-well-known-api
common:
- group: commercial
  href: https://artifacts.apis.io/mireye/plans/mireye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mireye-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://mireye.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mireye.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mireye.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mireye.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mireye.ai/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://www.mireye.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mireye.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mireye.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mireye.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.mireye.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.mireye.ai/mcp/troubleshooting
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mireye-Labs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mireye.com
- group: agent
  href: https://artifacts.apis.io/mireye/mcp/mireye-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mireye-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mireye/llms/mireye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mireye-llms.txt
- group: agent
  href: https://artifacts.apis.io/mireye/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mireye/well-known/mireye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mireye-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mireye/authentication/mireye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mireye-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mireye/scopes/mireye-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mireye-scopes.yml
- group: design
  href: https://artifacts.apis.io/mireye/conventions/mireye-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mireye-conventions.yml
- group: design
  href: https://artifacts.apis.io/mireye/errors/mireye-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mireye-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mireye/lifecycle/mireye-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mireye-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mireye/conformance/mireye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mireye-conformance.yml
- group: design
  href: https://artifacts.apis.io/mireye/data-model/mireye-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mireye-data-model.yml
- group: other
  href: https://artifacts.apis.io/mireye/overlays/mireye-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mireye-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/mireye/cli/mireye-cli.yml
  title: ''
  type: CLI
  url: cli/mireye-cli.yml
- group: build
  href: https://artifacts.apis.io/mireye/packages/mireye-packages.yml
  title: ''
  type: Packages
  url: packages/mireye-packages.yml
- group: auth
  href: https://artifacts.apis.io/mireye/security/mireye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mireye-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mireye/agentic-access/mireye-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mireye-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mireye/terms/mireye-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mireye-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mireye/privacy/mireye-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mireye-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mireye/eligibility/mireye-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mireye-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mireye/ai-preferences/mireye-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mireye-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mireye/data-license/mireye-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mireye-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mireye-labs/mireye-earth-mcp
created: '2026-07-17'
description: 'Mireye is infrastructure for physical-world AI agents, turning any US latitude and longitude into sourced, structured geospatial ground truth. Its Mireye Earth API exposes two HTTP endpoints — POST /v1/fetch for deterministic per-field values and POST /v1/ask for natural-language, citation-backed Q&A — plus GET /v1/meta/fields for a self-describing catalog of 175+ fields across seven layers (terrain, land cover, built environment, utilities and energy, climate and resource, hazards, and parcels and boundaries) and 14 preset bundles. Every value carries provenance: the source identifier, upstream URL, dataset vintage, timestamp, and a confidence rating, sourced from federal agencies (USGS, NOAA, USDA, USFS, FEMA, EPA, EIA, NREL, US Census) and open and commercial datasets (Sentinel-2, Overture Maps, Regrid). Mireye also runs a hosted OAuth 2.1 MCP server (com.mireye/earth) and a local stdio adapter so agents in Claude, Cursor, and custom loops can query the earth as easily as
  the web. Founded 2026 by Ansh Chokshi and Shashwat Kapoor; Y Combinator S26.'
finops:
- has_sources: true
  method: derived
  name: Mireye Finops
  primary_unit: enriched parcel
  service_category: ''
  slug: mireye-finops
  template: false
image: https://www.mireye.com/assets/favicon-Bk0nCQH7.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.mireye.com over HTTP; 2 tools listed.
  name: Mireye MCP Server
  slug: com-mireye-earth
modified: '2026-09-16'
name: Mireye
nav: Providers
network: true
overview: 'Mireye publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Ask API, Ask Site API, Auth API, and 14 more. Tagged areas include Company, Geospatial, Geographic Information System, Location, and AI Agents.


  The Mireye catalog on APIs.io includes 1 Spectral governance ruleset.


  Mireye''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 29 more developer resources.'
plans:
- name: Mireye Plans Pricing
  plan_count: 6
  slug: mireye-plans-pricing
- name: Mireye Price Estimates
  plan_count: 0
  slug: mireye-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Mireye API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 2
  slug: mireye-rules
scopes:
- name: Mireye Scopes
  scope_count: 1
  slug: mireye-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 16.6
      score: 26.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.03
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 40.6
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/mireye/mireye-2026-08-07T183719.png
security:
- kind: authentication
  name: Mireye Authentication
  slug: mireye-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Mireye Domain Security
  slug: mireye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: mireye-earth
  slug: mireye-earth
  url: https://artifacts.apis.io/mireye/skills/mireye-earth.md
- name: Assess flood risk for a US coordinate
  slug: mireye-flood-risk-check
  url: https://artifacts.apis.io/mireye/skills/mireye-flood-risk-check.md
slug: mireye
tags:
- Company
- Geospatial
- Geographic Information System
- Location
- AI Agents
- MCP
- Government Data
- Risk Management
- Insurance
- Data
website: https://mireye.ai
---

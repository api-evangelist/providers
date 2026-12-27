---
access_model:
  confidence: medium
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
    cli: na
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 2
  name: restosignals-com Agentic Access
  operation_count: 31
  slug: restosignals-com-agentic-access
  summary_line: 31 operations · 16 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Account API from restosignals-com — 1 operation(s) for account.
  name: restosignals-com Account API
  phrasing_intents:
  - id: account_v1_account_get
    intent: Get my account summary
    question: How do I see my account details when the dashboard is on another origin?
  phrasing_ops: 1
  slug: restosignals-com-account-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Auth API from restosignals-com — 7 operation(s) for auth.
  name: restosignals-com Auth API
  phrasing_intents:
  - id: signup_auth_signup_post
    intent: Sign up for restaurant opening leads
    question: How do I sign up for leads on restaurants opening in the next 6 months?
  - id: auth_confirm_auth_confirm_get
    intent: Confirm my email address
    question: How do I verify my email after signing up?
  - id: confirm_resend_auth_confirm_resend_post
    intent: Resend the email verification link
    question: Can I get the verification email sent again?
  - id: login_auth_login_post
    intent: Log in to my account
    question: How do I log in to my restaurant leads account?
  - id: forgot_password_auth_forgot_post
    intent: Request a password reset link
    question: How do I reset my password if I forgot it?
  - id: reset_password_auth_reset_post
    intent: Reset my password with a reset link
    question: How do I set a new password after clicking the reset link?
  - id: logout_auth_logout_post
    intent: Log out of my account
    question: How do I log out of my restaurant leads account?
  phrasing_ops: 7
  slug: restosignals-com-auth-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Billing API from restosignals-com — 2 operation(s) for billing.
  name: restosignals-com Billing API
  phrasing_intents:
  - id: subscribe_billing_subscribe_post
    intent: Subscribe to the billing service
    question: How do I sign up for the billing service?
  - id: topup_billing_topup_post
    intent: Top up the billing service
    question: How do I add more funds to the billing service?
  phrasing_ops: 2
  slug: restosignals-com-billing-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Config API from restosignals-com — 1 operation(s) for config.
  name: restosignals-com Config API
  phrasing_intents:
  - id: config_v1_config_get
    intent: Get the API configuration
    question: What does the API configuration return?
  phrasing_ops: 1
  slug: restosignals-com-config-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The export API from restosignals-com — 1 operation(s) for export.
  name: restosignals-com Export API
  phrasing_intents:
  - id: export_v1_export_get
    intent: Export restaurant opening leads
    question: Which bars and restaurants are opening in a city in the next few months?
  phrasing_ops: 1
  slug: restosignals-com-export-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Health API from restosignals-com — 1 operation(s) for health.
  name: restosignals-com Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the API health
    question: Is the restaurant opening-leads API up and responding?
  phrasing_ops: 1
  slug: restosignals-com-health-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Keys API from restosignals-com — 2 operation(s) for keys.
  name: restosignals-com Keys API
  phrasing_intents:
  - id: create_key_v1_keys_post
    intent: Create a search key
    question: How do I get a key to search for restaurant openings?
  - id: revoke_key_v1_keys_revoke_post
    intent: Revoke a search key
    question: How do I revoke a search key I no longer use?
  phrasing_ops: 2
  slug: restosignals-com-keys-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Mcp API from restosignals-com — 1 operation(s) for mcp.
  name: restosignals-com MCP API
  phrasing_intents:
  - id: mcp_descriptor_mcp_get
    intent: Describe the MCP endpoint
    question: What does the MCP endpoint do?
  - id: mcp_post_mcp_post
    intent: Post to the MCP endpoint
    question: How do I post to the MCP endpoint?
  phrasing_ops: 2
  slug: restosignals-com-mcp-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Me API from restosignals-com — 1 operation(s) for me.
  name: restosignals-com Me API
  phrasing_intents:
  - id: me_v1_me_get
    intent: Get my RestoSignals account
    question: Which RestoSignals account am I signed in with?
  phrasing_ops: 1
  slug: restosignals-com-me-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The openings API from restosignals-com — 5 operation(s) for openings.
  name: restosignals-com Openings API
  phrasing_intents:
  - id: openings_v1_openings_get
    intent: Find new restaurant openings
    question: Which bars and restaurants are opening in a city in the next few months?
  - id: app_openings_v1_app_openings_get
    intent: Find openings for the app
    question: Can the app show openings in a city that match a signal type?
  - id: app_export_v1_app_export_get
    intent: Export app opening leads
    question: Can I export app opening leads as a CSV?
  - id: app_coverage_v1_app_coverage_get
    intent: See which states app covers
    question: In which states does the app actually cover venues?
  - id: openings_latest_v1_openings_latest_get
    intent: Get the newest openings
    question: What's the latest opening in a state?
  phrasing_ops: 5
  slug: restosignals-com-openings-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Register API from restosignals-com — 1 operation(s) for register.
  name: restosignals-com Register API
  phrasing_intents:
  - id: register_anonymous_v1_register_post
    intent: Mint an anonymous trial key
    question: Can I get a trial key without giving an email?
  phrasing_ops: 1
  slug: restosignals-com-register-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The signals API from restosignals-com — 1 operation(s) for signals.
  name: restosignals-com Signals API
  phrasing_intents:
  - id: signals_v1_signals_get
    intent: List restaurant opening signals
    question: Which bars and restaurants are opening in a city over the next few months?
  phrasing_ops: 1
  slug: restosignals-com-signals-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Usage API from restosignals-com — 1 operation(s) for usage.
  name: restosignals-com Usage API
  phrasing_intents:
  - id: usage_v1_usage_get
    intent: Check account usage and credit stats
    question: How many API calls have I used this month?
  phrasing_ops: 1
  slug: restosignals-com-usage-api
- baseURL: https://api.restosignals.com
  baseurl_source: declared
  description: The Webhooks API from restosignals-com — 4 operation(s) for webhooks.
  name: restosignals-com Webhooks API
  phrasing_intents:
  - id: inbound_webhook_webhooks_inbound_post
    intent: Resend an inbound email as a webhook
    question: How do I forward an email received in my inbox to a webhook?
  - id: razorpay_webhook_webhooks_razorpay_post
    intent: Verify and process a grant webhook
    question: How do I verify a signature on a grant webhook?
  - id: list_webhooks_v1_webhooks_get
    intent: List registered webhooks
    question: Which webhooks have I registered?
  - id: register_webhook_v1_webhooks_post
    intent: Register a webhook URL
    question: How do I start receiving notifications at a URL?
  - id: delete_webhook_v1_webhooks__wid__delete
    intent: Delete a webhook
    question: How do I stop notifications going to a webhook?
  phrasing_ops: 5
  slug: restosignals-com-webhooks-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/restosignals-com/capabilities/restosignals-com-capability-edges.yml
  title: restosignals-com Business Capability Map
  type: CapabilityMap
  url: capabilities/restosignals-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/restosignals-com/agentic-access/restosignals-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restosignals-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/restosignals-com/plans/restosignals-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restosignals-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/restosignals-com/rules/restosignals-com-rules.yml
  title: ''
  type: Spectral
  url: rules/restosignals-com-rules.yml
- group: design
  href: https://artifacts.apis.io/restosignals-com/json-ld/restosignals-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/restosignals-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/restosignals-com/vocabulary/restosignals-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/restosignals-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/restosignals-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/restosignals-com/data-model/restosignals-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/restosignals-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/restosignals-com/authentication/restosignals-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/restosignals-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/restosignals-com/errors/restosignals-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/restosignals-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/restosignals-com/conformance/restosignals-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/restosignals-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/restosignals-com/llms/restosignals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/restosignals-com-llms.txt
- group: build
  href: https://artifacts.apis.io/restosignals-com/mcp/restosignals-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/restosignals-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/restosignals-com/mcp/restosignals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/restosignals-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/restosignals-com/well-known/restosignals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/restosignals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/restosignals-com/hosts/restosignals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/restosignals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/restosignals-com/vendors/restosignals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/restosignals-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/restosignals-com/security/restosignals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restosignals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restosignals.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://restosignals.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://restosignals.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://restosignals.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://restosignals.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://restosignals.com/contact
- group: company
  title: ''
  type: Blog
  url: https://restosignals.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://restosignals.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://restosignals.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://restosignals.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://restosignals.com/privacy
- group: commercial
  href: https://artifacts.apis.io/restosignals-com/terms/restosignals-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/restosignals-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/restosignals-com/privacy/restosignals-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/restosignals-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/restosignals-com/eligibility/restosignals-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/restosignals-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://restosignals.com/.well-known/agent-skills/index.json
created: '2026-10-31'
description: RestoSignals provides pre‑opening restaurant leads by aggregating public government data such as liquor licenses, permits and business filings across multiple US states. The service fuses these signals into a single scored venue, delivering clean JSON that can be integrated into CRMs or other workflows. Users can query the REST API to retrieve openings, filter by state, score thresholds, and limit results. Pricing includes a free tier with 100 trial leads and paid plans for unlimited access. The platform also offers a developer portal with documentation, API reference, and support resources.
image: https://restosignals.com/og-restosignals.png
jsonld:
- class_count: 2
  name: Restosignals Com Context
  property_count: 6
  slug: restosignals-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.restosignals.com.
  name: restosignals-com MCP Server
  slug: restosignals-com-mcp-yml
modified: '2026-10-31'
name: restosignals-com
nav: Providers
network: true
overview: 'restosignals-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Auth API, Billing API, and 11 more. Tagged areas include Restaurant, Data, MCP, and Lead Generation.


  The restosignals-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  restosignals-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: restosignals-com Plans Pricing
  plan_count: 2
  slug: restosignals-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: restosignals-com API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: restosignals-com-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.32
  coverage:
    artifact_dirs: 32
    catalog_earned: 50.0
    catalog_earned_first_party: 8.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 19.7
    contract_quality: 40.9
    developer_ergonomics: 62.1
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/restosignals-com/restosignals-com-2026-11-03T142219.png
security:
- kind: authentication
  name: restosignals-com Authentication
  slug: restosignals-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: restosignals-com Domain Security
  slug: restosignals-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: coverage
  slug: coverage
  url: https://artifacts.apis.io/restosignals-com/skills/coverage.md
- name: new-openings
  slug: new-openings
  url: https://artifacts.apis.io/restosignals-com/skills/new-openings.md
- name: venue-signals
  slug: venue-signals
  url: https://artifacts.apis.io/restosignals-com/skills/venue-signals.md
- name: watch-area
  slug: watch-area
  url: https://artifacts.apis.io/restosignals-com/skills/watch-area.md
slug: restosignals-com
tags:
- Restaurant
- Data
- MCP
- Lead Generation
website: https://restosignals.com/
---

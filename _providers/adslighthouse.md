---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 5
  name: Ads Lighthouse Agentic Access
  operation_count: 100
  slug: adslighthouse-agentic-access
  summary_line: 100 operations · 32 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Account API from Ads Lighthouse — 6 operation(s) for account.
  name: Ads Lighthouse Account API
  phrasing_intents:
  - id: get_account
    intent: Check plan, usage and rate limit
    question: How much check allowance do I have left this month?
  - id: get_time_zone
    intent: Get my personal time zone
    question: Which time zone does the app show dates and times in for me?
  - id: update_time_zone
    intent: Change my personal time zone
    question: How do I change the time zone my dates and times are shown in?
  - id: get_theme
    intent: Get my personal theme
    question: Is my app appearance set to light, dark or system?
  - id: update_theme
    intent: Change my personal theme
    question: How do I switch the app appearance to dark mode?
  - id: list_accounts
    intent: List accounts this credential can use
    question: Which accounts can this API key access?
  - id: get_account_overview
    intent: Get plan limits, subscription and forecast
    question: What is my plan's subscription status and when does it end?
  - id: get_email_preferences
    intent: Get my email preferences
    question: Which product emails and the newsletter am I subscribed to?
  phrasing_ops: 9
  slug: adslighthouse-account-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Alerts API from Ads Lighthouse — 6 operation(s) for alerts.
  name: Ads Lighthouse Alerts API
  phrasing_intents:
  - id: list_alert_events
    intent: List alerts fired across the account
    question: Which competitor ads have been detected across my account this week?
  - id: list_alert_rules
    intent: List alert rules configured in the account
    question: What alert rules are set up for my account?
  - id: create_alert_rule
    intent: Create an alert rule
    question: How do I get a Slack notification when a competitor starts advertising?
  - id: get_alert_rule
    intent: Get one alert rule
    question: Where is a particular alert rule sending its notifications?
  - id: update_alert_rule
    intent: Enable, disable or change an alert rule
    question: How do I pause an alert rule without deleting it?
  - id: delete_alert_rule
    intent: Delete an alert rule and its history
    question: How do I permanently remove an alert rule?
  - id: send_test_alert
    intent: Send a test alert through an alert rule
    question: How do I check that my webhook endpoint receives alerts correctly?
  - id: rotate_webhook_secret
    intent: Replace a webhook rule's signing secret
    question: How do I rotate the signing secret on a webhook alert rule?
  phrasing_ops: 9
  slug: adslighthouse-alerts-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Checks API from Ads Lighthouse — 2 operation(s) for checks.
  name: Ads Lighthouse Checks API
  phrasing_intents:
  - id: run_realtime_check
    intent: Run an on-demand check of keywords
    question: How do I check my brand's keywords on demand across devices and locations?
  - id: list_check_activity
    intent: List a project's recent checks
    question: What background checks and queued searches has my project run recently?
  - id: get_check_status
    intent: Check progress of an on-demand run
    question: How many searches of my on-demand check have completed?
  phrasing_ops: 3
  slug: adslighthouse-checks-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Google API from Ads Lighthouse — 4 operation(s) for google.
  name: Ads Lighthouse Google API
  phrasing_intents:
  - id: list_google_connections
    intent: List Google Ads and Search Console connections
    question: Which Google Ads or Search Console connections exist in my project?
  - id: list_google_accounts
    intent: List Google accounts a connection can read
    question: Which Google Ads accounts or Search Console sites can a connection read?
  - id: run_google_ads_report
    intent: Run a Google Ads keyword or search terms report
    question: How do I get keyword performance from Google Ads for a date range?
  - id: run_search_console_report
    intent: Run a Search Console report
    question: How do I get organic search clicks and impressions for a site?
  phrasing_ops: 4
  slug: adslighthouse-google-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Keywords API from Ads Lighthouse — 4 operation(s) for keywords.
  name: Ads Lighthouse Keywords API
  phrasing_intents:
  - id: list_keywords
    intent: List keywords monitored in a project
    question: Which keywords is my project tracking and how many ads have shown for each?
  - id: add_keywords
    intent: Add keywords to a project
    question: How do I add new keywords to a project?
  - id: remove_keywords
    intent: Stop monitoring several keywords
    question: How do I stop tracking up to 100 keywords at once?
  - id: remove_keyword
    intent: Stop monitoring one keyword
    question: How do I stop tracking a single keyword?
  - id: get_keyword_report
    intent: Get a keyword's ad and check report
    question: How many ads and checks has one keyword had?
  - id: list_keyword_ads
    intent: List advertisers or ads for a keyword
    question: Who is advertising for a keyword and how many times?
  phrasing_ops: 6
  slug: adslighthouse-keywords-api
- baseURL: https://fastgpu.co
  baseurl_source: contract
  description: Match an AI workload to the cheapest live GPU that can run it. No key required.
  name: Ads Lighthouse Matching API
  phrasing_intents:
  - id: match_workload
    intent: Find the cheapest GPU to run a job
    question: What is the cheapest GPU setup to serve Llama 3 70B?
  phrasing_ops: 1
  slug: adslighthouse-matching-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Observations API from Ads Lighthouse — 2 operation(s) for observations.
  name: Ads Lighthouse Observations API
  phrasing_intents:
  - id: list_observations
    intent: List paid ads found in monitoring checks
    question: Which paid ads did my monitoring checks find for a keyword?
  - id: list_organic_observations
    intent: List organic search results
    question: What organic results did my monitoring checks capture?
  phrasing_ops: 2
  slug: adslighthouse-observations-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Policy API from Ads Lighthouse — 8 operation(s) for policy.
  name: Ads Lighthouse Policy API
  phrasing_intents:
  - id: list_policy_rules
    intent: List a project's policy rules
    question: Which forbidden terms, promo codes and position limits are set up in my policy rules?
  - id: create_policy_rule
    intent: Create a policy rule
    question: How do I block ads that mention certain forbidden terms?
  - id: get_policy_rule
    intent: Get one policy rule
    question: What parameters does a specific policy rule use?
  - id: update_policy_rule
    intent: Rename, pause or reconfigure a policy rule
    question: How do I pause a policy rule without deleting it?
  - id: delete_policy_rule
    intent: Delete a policy rule
    question: How do I remove a policy rule I no longer use?
  - id: preview_policy_rule
    intent: Preview a draft rule against saved checks
    question: Will a draft policy rule catch any ads before I save it?
  - id: evaluate_policy_rules
    intent: Re-run policy rules against saved checks
    question: How do I re-evaluate every enabled policy rule against older saved checks?
  - id: list_policy_cases
    intent: List policy cases
    question: Which policy cases are open or assigned to me?
  phrasing_ops: 12
  slug: adslighthouse-policy-api
- baseURL: https://fastgpu.co
  baseurl_source: contract
  conformant_ops: 2
  description: Live GPU rental prices, cheapest first. /api/v1/gpus needs no key.
  name: Ads Lighthouse Prices API
  phrasing_intents:
  - id: list_gpu_prices
    intent: Compare cheapest live GPU prices
    question: Which cloud provider rents an H100 for the least per GPU-hour right now?
  - id: list_gpu_fixings
    intent: List daily GPU price fixings
    question: What did GPU prices fix at each day this week?
  - id: list_gpu_availability
    intent: Check how often a GPU is actually rentable
    question: How often could a B200 be rented over the last 30 days?
  - id: get_gpu_price_risk
    intent: Get GPU price volatility and spread
    question: How volatile are GPU prices over the last 30 days?
  - id: list_aws_capacity_blocks
    intent: List AWS Capacity Block offers
    question: When can I start a block of H100s and what would it cost?
  - id: list_price_changes
    intent: List GPU price changes
    question: Has a provider changed its GPU price recently?
  - id: get_gpu_offers
    intent: Get every live GPU offer
    question: Can I get the full live feed of GPU offers for a dashboard?
  phrasing_ops: 7
  slug: adslighthouse-prices-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Projects API from Ads Lighthouse — 5 operation(s) for projects.
  name: Ads Lighthouse Projects API
  phrasing_intents:
  - id: list_projects
    intent: List the account's projects
    question: Which brands am I monitoring across my account?
  - id: create_project
    intent: Create a project and start its first checks
    question: How do I start monitoring a brand for the first time?
  - id: get_project_details
    intent: Get a project's configuration and data coverage
    question: What default market and locations does a project use?
  - id: update_project
    intent: Change a project's monitoring settings
    question: Can I change the keywords a project monitors?
  - id: delete_project
    intent: Permanently delete a project and its data
    question: How do I delete a project and its saved observations?
  - id: preview_check_demand
    intent: Forecast checks and allowance for a proposed change
    question: Will a proposed project configuration fit my plan's limits?
  - id: get_monitoring_options
    intent: List markets, engines and schedules available for projects
    question: Which markets and search engines can I configure a project with?
  - id: search_locations
    intent: Find cities and regions available for monitoring
    question: Which cities can I monitor in a given country?
  phrasing_ops: 8
  slug: adslighthouse-projects-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Redirect chains API from Ads Lighthouse — 2 operation(s) for redirect chains.
  name: Ads Lighthouse Redirect chains API
  phrasing_intents:
  - id: trace_redirects
    intent: Trace a saved ad destination
    question: How do I inspect the redirect path of a saved ad destination?
  - id: list_redirect_chains
    intent: List redirect chains for a project
    question: Which redirect chains did my ads follow in the last 30 days?
  - id: get_redirect_chain
    intent: Get one redirect chain
    question: What happened on each hop of a specific redirect chain?
  phrasing_ops: 3
  slug: adslighthouse-redirect-chains-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Reports API from Ads Lighthouse — 25 operation(s) for reports.
  name: Ads Lighthouse Reports API
  phrasing_intents:
  - id: list_advertisers
    intent: List domains seen advertising on monitored searches
    question: Which domains have shown ads on my brand's monitored keywords?
  - id: list_affiliate_findings
    intent: List affiliate IDs found behind brand-using ads
    question: Which affiliate IDs have been found behind ads that use my brand?
  - id: get_analytics
    intent: Get chart-ready paid-search and Shopping aggregates
    question: What are the paid-search and Shopping aggregates for my project?
  - id: get_summary
    intent: Get headline numbers for a project
    question: What are the headline numbers for my project over a window?
  - id: get_timeseries
    intent: Chart advertiser visibility over time
    question: How has visibility of a particular advertiser changed over time?
  - id: get_advertiser
    intent: Get metrics for one advertiser
    question: What are the metrics for a specific advertiser on my monitored searches?
  - id: list_competitors
    intent: List competitors in a project's ad results
    question: Who ranks ahead of me as an advertiser on my project's monitored keywords?
  - id: set_advertiser_classification
    intent: Classify an advertiser as a competitor or other
    question: How do I mark an advertiser as a competitor?
  phrasing_ops: 26
  slug: adslighthouse-reports-api
- baseURL: https://fastgpu.co
  baseurl_source: contract
  description: Launch and manage GPUs through FastGPU (API key required).
  name: Ads Lighthouse Router API
  phrasing_intents:
  - id: router_launch
    intent: Route and provision a GPU instance
    question: How do I launch a GPU instance that runs my training job?
  - id: router_list_instances
    intent: List my GPU instances and wallet balance
    question: Which GPU instances am I running and how much is left in my wallet?
  - id: router_get_instance
    intent: Get one GPU instance's status and connection
    question: Where do I get the connection URL for a GPU instance once it's running?
  - id: router_terminate
    intent: Terminate a GPU instance
    question: How do I stop a GPU instance and settle the wallet?
  phrasing_ops: 4
  slug: adslighthouse-router-api
- baseURL: https://adslighthouse.com/api/v1
  baseurl_source: declared
  description: The Team API from Ads Lighthouse — 5 operation(s) for team.
  name: Ads Lighthouse Team API
  phrasing_intents:
  - id: list_team
    intent: List team members and invitations
    question: Who are the members of my account and what roles do they hold?
  - id: invite_team_member
    intent: Invite someone to the account
    question: How do I invite a colleague to join my account?
  - id: resend_invitation
    intent: Resend an open invitation
    question: How do I send an invitation link again to someone who hasn't accepted?
  - id: cancel_invitation
    intent: Revoke an open invitation
    question: How do I cancel an invitation that hasn't been accepted yet?
  - id: change_member_role
    intent: Promote or demote a team member
    question: How do I make a member an admin?
  - id: remove_team_member
    intent: Remove someone from the account
    question: How do I remove a colleague from my account?
  phrasing_ops: 6
  slug: adslighthouse-team-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/adslighthouse/mcp/adslighthouse-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/adslighthouse-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/adslighthouse/capabilities/adslighthouse-capability-edges.yml
  title: Ads Lighthouse Business Capability Map
  type: CapabilityMap
  url: capabilities/adslighthouse-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adslighthouse/agentic-access/adslighthouse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adslighthouse-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/adslighthouse/plans/adslighthouse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adslighthouse-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adslighthouse/rules/adslighthouse-rules.yml
  title: ''
  type: Spectral
  url: rules/adslighthouse-rules.yml
- group: design
  href: https://artifacts.apis.io/adslighthouse/json-ld/adslighthouse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adslighthouse-context.jsonld
- group: design
  href: https://artifacts.apis.io/adslighthouse/vocabulary/adslighthouse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adslighthouse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adslighthouse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adslighthouse/data-model/adslighthouse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adslighthouse-data-model.yml
- group: design
  href: https://artifacts.apis.io/adslighthouse/conventions/adslighthouse-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adslighthouse-conventions.yml
- group: design
  href: https://artifacts.apis.io/adslighthouse/conventions/adslighthouse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adslighthouse-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://adslighthouse.com/security
- group: design
  href: https://artifacts.apis.io/adslighthouse/errors/adslighthouse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adslighthouse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adslighthouse/conformance/adslighthouse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adslighthouse-conformance.yml
- group: other
  href: https://artifacts.apis.io/adslighthouse/overlays/adslighthouse-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adslighthouse-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/adslighthouse/llms/adslighthouse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adslighthouse-llms.txt
- group: agent
  href: https://artifacts.apis.io/adslighthouse/well-known/adslighthouse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adslighthouse-well-known.yml
- group: other
  href: https://artifacts.apis.io/adslighthouse/hosts/adslighthouse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adslighthouse-hosts.yml
- group: other
  href: https://artifacts.apis.io/adslighthouse/vendors/adslighthouse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adslighthouse-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://adslighthouse.com/integrations/webhooks
- group: auth
  title: ''
  type: Security
  url: https://adslighthouse.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://adslighthouse.com/changelog
- group: auth
  href: https://artifacts.apis.io/adslighthouse/authentication/adslighthouse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adslighthouse-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adslighthouse/security/adslighthouse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adslighthouse-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adslighthouse/security/adslighthouse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adslighthouse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adslighthouse/security/adslighthouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adslighthouse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adslighthouse.com
- group: docs
  title: ''
  type: Documentation
  url: https://adslighthouse.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://adslighthouse.com/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://adslighthouse.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://adslighthouse.com/help
- group: company
  title: ''
  type: Blog
  url: https://adslighthouse.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://adslighthouse.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://adslighthouse.com/signup
- group: start
  title: ''
  type: Login
  url: https://adslighthouse.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adslighthouse.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adslighthouse.com/privacy
- group: commercial
  href: https://artifacts.apis.io/adslighthouse/terms/adslighthouse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adslighthouse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adslighthouse/privacy/adslighthouse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adslighthouse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adslighthouse/eligibility/adslighthouse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adslighthouse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adslighthouse/data-license/adslighthouse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adslighthouse-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://adslighthouse.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Ads Lighthouse provides brand search ad monitoring for Google and Bing, offering tools for advertisers, agencies, and affiliates to track brand appearances, compliance, and competition. The platform includes integrations with Slack, webhooks, email, and Google connections, delivering real‑time alerts, reports, and templates to help users manage paid‑search campaigns effectively.
finops:
- has_sources: true
  method: derived
  name: Ads Lighthouse Finops
  primary_unit: subscription
  service_category: ''
  slug: adslighthouse-finops
  template: false
image: https://adslighthouse.com/og-image.png
jsonld:
- class_count: 1
  name: Adslighthouse Context
  property_count: 2
  slug: adslighthouse-context
layout: provider
modified: '2026-10-12'
name: Ads Lighthouse
nav: Providers
network: true
overview: 'Ads Lighthouse publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Alerts API, Checks API, and 11 more. Tagged areas include Company, Advertising, Monitoring, and Brand Protection.


  The Ads Lighthouse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ads Lighthouse''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 34 more developer resources.'
plans:
- name: Ads Lighthouse Plans Pricing
  plan_count: 5
  slug: adslighthouse-plans-pricing
- name: Ads Lighthouse Price Estimates
  plan_count: 0
  slug: adslighthouse-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Ads Lighthouse API Rules
  rule_count: 17
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 0
  slug: adslighthouse-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 53.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.3
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.0
    catalog_earned_first_party: 12.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 19.7
    contract_quality: 59.1
    developer_ergonomics: 36.6
    discoverability: 66.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/adslighthouse/adslighthouse-2026-11-03T120321.png
security:
- kind: authentication
  name: Ads Lighthouse Authentication
  slug: adslighthouse-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ads Lighthouse Domain Security
  slug: adslighthouse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ads Lighthouse Vulnerability Disclosure
  slug: adslighthouse-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Ads Lighthouse Trust Center
  slug: adslighthouse-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: adslighthouse-create-and-view-project
  slug: adslighthouse-create-and-view-project
  url: https://artifacts.apis.io/adslighthouse/skills/adslighthouse-create-and-view-project.md
- name: adslighthouse-create-report-pdf
  slug: adslighthouse-create-report-pdf
  url: https://artifacts.apis.io/adslighthouse/skills/adslighthouse-create-report-pdf.md
- name: adslighthouse-view-account-overview
  slug: adslighthouse-view-account-overview
  url: https://artifacts.apis.io/adslighthouse/skills/adslighthouse-view-account-overview.md
slug: adslighthouse
tags:
- Company
- Advertising
- Monitoring
- Brand Protection
website: https://adslighthouse.com
---

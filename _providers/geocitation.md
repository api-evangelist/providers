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
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: GEOCitation Agentic Access
  operation_count: 58
  slug: geocitation-agentic-access
  summary_line: 58 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The audits API from GEOCitation — 8 operation(s) for audits.
  name: GEOCitation Audits API
  phrasing_intents:
  - id: create_audit_v1_audits_post
    intent: Start a content gap or market audit
    question: How do I find content gaps for a keyword in a country?
  - id: list_audits_v1_audits_get
    intent: List my content gap and market audits
    question: Which content gap and market audits have I run?
  - id: stream_audit_v1_audits__audit_id__stream_get
    intent: Watch an audit's live events
    question: Can I get live progress events for an audit as they happen?
  - id: get_audit_status_v1_audits__audit_id__status_get
    intent: Check an audit's status
    question: Has my audit finished yet?
  - id: list_audit_events_v1_audits__audit_id__events_get
    intent: List an audit's event history
    question: What events happened during my audit?
  - id: get_audit_outputs_v1_audits__audit_id__outputs_get
    intent: Get an audit's output blocks
    question: Which sources did the audit cite for each prompt?
  - id: retry_doc_node_v1_audits__audit_id__retry_doc__doc_slot__post
    intent: Relaunch the DOC node of an audit
    question: The DOC node of my audit timed out, can I restart just it?
  - id: get_audit_v1_audits__audit_id__get
    intent: Get an audit's full output
    question: Where do I get the complete output JSON of an audit?
  phrasing_ops: 10
  slug: geocitation-audits-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The gdpr API from GEOCitation — 1 operation(s) for gdpr.
  name: GEOCitation Gdpr API
  phrasing_intents:
  - id: create_opt_out_v1_opt_out_post
    intent: Add a domain to the GDPR opt-out list
    question: How do I add a domain to the GDPR opt-out list?
  - id: list_opt_outs_v1_opt_out_get
    intent: List GDPR opt-out domains
    question: Which domains have opted out of GDPR processing?
  phrasing_ops: 2
  slug: geocitation-gdpr-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The health API from GEOCitation — 2 operation(s) for health.
  name: GEOCitation Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check service health
    question: Is the service up and responding?
  - id: health_detailed_health_detailed_get
    intent: Check detailed health with Redis and circuit breaker
    question: Is Redis up and the circuit breaker healthy?
  phrasing_ops: 2
  slug: geocitation-health-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The meta API from GEOCitation — 3 operation(s) for meta.
  name: GEOCitation Meta API
  phrasing_intents:
  - id: get_kpi_catalog_v1_meta_kpi_catalog_get
    intent: List all KPIs and their scores
    question: What KPIs are in the KPI catalog, and what are their scores?
  - id: get_icp_priority_v1_meta_icp_priority__icp_key__get
    intent: Get KPI priority for an ICP
    question: Which KPIs are most important for a given ideal customer profile?
  - id: get_branding_v1_meta_branding_get
    intent: Get KPI labels in French and English
    question: What are the French and English labels for the 50 KPIs?
  phrasing_ops: 3
  slug: geocitation-meta-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The opt-out API from GEOCitation — 1 operation(s) for opt-out.
  name: GEOCitation Opt Out API
  phrasing_intents:
  - id: create_opt_out_v1_opt_out_post
    intent: Add a domain to the GDPR opt-out list
    question: How do I add a domain to the GDPR opt-out list?
  - id: list_opt_outs_v1_opt_out_get
    intent: List domains on the GDPR opt-out list
    question: Which domains have been added to the GDPR opt-out list?
  phrasing_ops: 2
  slug: geocitation-opt-out-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The usage API from GEOCitation — 1 operation(s) for usage.
  name: GEOCitation Usage API
  phrasing_intents:
  - id: read_usage_v1_usage_get
    intent: Check my audit quota usage
    question: How many content gap audits have I used this month?
  phrasing_ops: 1
  slug: geocitation-usage-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The agent-tasks API from GEOCitation — 1 operation(s) for agent-tasks.
  name: GEOCitation Agent Tasks API
  phrasing_intents:
  - id: list_agent_tasks_v1_agent_tasks_get
    intent: List agent tasks across campaigns
    question: What tasks has my account's agent completed across all campaigns?
  phrasing_ops: 1
  slug: geocitation-agent-tasks-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The agents API from GEOCitation — 9 operation(s) for agents.
  name: GEOCitation Agents API
  phrasing_intents:
  - id: run_output_aggregator_v1_agents_output_aggregator_run_post
    intent: Run the Graphe 3 Output Engine on a finished audit
    question: How do I launch the Graphe 3 Output Engine on an audit that already finished?
  - id: run_fan_query_group_v1_agents_fan_query_run_group_post
    intent: Run a multi-keyword fan query across engines
    question: Can I run a fan query for several keywords at once, grouped under one parent run?
  - id: list_fan_query_drafts_v1_agents_fan_query_runs_get
    intent: List finished fan queries not yet used in a campaign
    question: Which finished fan queries are still drafts I could reuse in a campaign?
  - id: patch_fan_query_queries_v1_agents_fan_query__audit_id__queries_patch
    intent: Edit or add queries to a finished fan query
    question: How do I add or edit queries on a fan query run that's already finished?
  - id: import_fan_query_v1_agents_fan_query_import_post
    intent: Import my own queries as a finished fan query run
    question: Can I import my own queries instead of having them generated?
  - id: run_agent_graph_v1_agents__graph_name__run_post
    intent: Run a LangGraph agent for one keyword
    question: How do I run a fan query agent on a single keyword?
  - id: run_agent_graph_batch_v1_agents__graph_name__run_batch_post
    intent: Run several audits in one request
    question: Can I run multiple audits in a single bulk request?
  - id: create_agent_schedule_v1_agents__graph_name__schedule_post
    intent: Schedule a recurring run for an agent
    question: How do I schedule an agent to run on a recurring cron schedule?
  phrasing_ops: 10
  slug: geocitation-agents-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The campaigns API from GEOCitation — 8 operation(s) for campaigns.
  name: GEOCitation Campaigns API
  phrasing_intents:
  - id: create_campaign_v1_campaigns_post
    intent: Create a tracking campaign
    question: How do I set up a new tracking campaign?
  - id: list_campaigns_v1_campaigns_get
    intent: List my tracking campaigns
    question: Which tracking campaigns do I have set up?
  - id: get_campaign_v1_campaigns__campaign_id__get
    intent: Get a tracking campaign
    question: What queries and competitors does a campaign track?
  - id: patch_campaign_v1_campaigns__campaign_id__patch
    intent: Update a tracking campaign
    question: How do I pause or resume a tracking campaign?
  - id: delete_campaign_v1_campaigns__campaign_id__delete
    intent: Delete a tracking campaign
    question: Can I delete a campaign that is still running?
  - id: run_tracking_tick_v1_campaigns__campaign_id__run_tracking_tick_post
    intent: Run a tracking campaign's daily tick
    question: How do I trigger a campaign's daily measurement manually?
  - id: get_campaign_queries_v1_campaigns__campaign_id__queries_get
    intent: List a campaign's queries
    question: Which queries does a campaign track, and what was their last result?
  - id: get_campaign_query_history_v1_campaigns__campaign_id__queries__fan_query_id__history_get
    intent: Get a query's measurement history
    question: How has one tracked query performed over time?
  phrasing_ops: 11
  slug: geocitation-campaigns-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The crawler-traffic API from GEOCitation — 3 operation(s) for crawler-traffic.
  name: GEOCitation Crawler Traffic API
  phrasing_intents:
  - id: connect_v1_crawler_traffic_connect_post
    intent: Connect a Cloudflare zone for crawler traffic
    question: How do I connect my Cloudflare zone so crawler traffic analysis can run?
  - id: run_v1_crawler_traffic_run_post
    intent: Run a crawler traffic analysis on a domain
    question: How do I see which pages Googlebot crawls most on my site?
  - id: read_status_v1_crawler_traffic__audit_id__status_get
    intent: Check a crawler traffic analysis
    question: Has my crawler traffic analysis finished?
  phrasing_ops: 3
  slug: geocitation-crawler-traffic-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The google-auth API from GEOCitation — 4 operation(s) for google-auth.
  name: GEOCitation Google Auth API
  phrasing_intents:
  - id: connect_v1_google_auth_connect_get
    intent: Get the Google consent URL
    question: How do I start a Google account connection for citation data?
  - id: read_status_v1_google_auth_status_get
    intent: Check the current Google connection status
    question: Is my Google account still connected for citation data?
  - id: disconnect_v1_google_auth_disconnect_post
    intent: Revoke the Google token and disconnect
    question: How do I disconnect my Google account?
  - id: callback_v1_google_auth_callback_get
    intent: Exchange the Google OAuth code for tokens
    question: How do I exchange the Google OAuth code for tokens?
  phrasing_ops: 4
  slug: geocitation-google-auth-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The report-pptx API from GEOCitation — 4 operation(s) for report-pptx.
  name: GEOCitation Report Pptx API
  phrasing_intents:
  - id: list_templates_v1_report_templates_get
    intent: List my PowerPoint report templates
    question: Which PowerPoint templates do I have saved for reports?
  - id: upload_template_v1_report_templates_post
    intent: Upload a PowerPoint report template
    question: How do I upload a PowerPoint template for reports?
  - id: delete_template_v1_report_templates__template_id__delete
    intent: Delete a report template
    question: Can I remove a report template I no longer use?
  - id: generate_report_v1_campaigns__campaign_id__reports_post
    intent: Generate a report PowerPoint for a campaign
    question: How do I generate a PowerPoint report for a campaign?
  - id: list_reports_v1_campaigns__campaign_id__reports_get
    intent: List a campaign's generated reports
    question: What PowerPoint reports have been generated for a campaign?
  - id: download_report_v1_campaigns__campaign_id__reports__report_id__download_get
    intent: Download a generated report PowerPoint
    question: How do I download a PowerPoint report that was already generated?
  phrasing_ops: 6
  slug: geocitation-report-pptx-api
- baseURL: https://api.geocitation.io/v1
  baseurl_source: declared
  description: The user-agents API from GEOCitation — 2 operation(s) for user-agents.
  name: GEOCitation User Agents API
  phrasing_intents:
  - id: list_user_agents_v1_user_agents_get
    intent: List my user agents and their activation status
    question: Which user agents are enabled on my account?
  - id: enable_user_agent_v1_user_agents__agent_type__put
    intent: Activate a user agent
    question: How do I turn on a user agent?
  - id: disable_user_agent_v1_user_agents__agent_type__delete
    intent: Deactivate a user agent
    question: How do I turn off a user agent?
  phrasing_ops: 3
  slug: geocitation-user-agents-api
artifact_total: 25
asyncapis:
- description: ''
  name: Geocitation Webhooks
  slug: geocitation-webhooks
common:
- group: other
  href: https://artifacts.apis.io/geocitation/capabilities/geocitation-capability-edges.yml
  title: GEOCitation Business Capability Map
  type: CapabilityMap
  url: capabilities/geocitation-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.geocitation.io
- group: agent
  href: https://artifacts.apis.io/geocitation/agentic-access/geocitation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geocitation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/geocitation/security/geocitation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/geocitation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/geocitation/security/geocitation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geocitation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/geocitation/authentication/geocitation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geocitation-authentication.yml
- group: design
  href: https://artifacts.apis.io/geocitation/errors/geocitation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geocitation-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/geocitation/rate-limits/geocitation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geocitation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/geocitation/plans/geocitation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geocitation-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/geocitation/conventions/geocitation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/geocitation-conventions.yml
- group: design
  href: https://artifacts.apis.io/geocitation/lifecycle/geocitation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/geocitation-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/geocitation/conformance/geocitation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geocitation-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.geocitation.io/en/security
- group: design
  href: https://artifacts.apis.io/geocitation/data-model/geocitation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geocitation-data-model.yml
- group: design
  href: https://artifacts.apis.io/geocitation/asyncapi/geocitation-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/geocitation-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/geocitation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/geocitation/llms/geocitation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geocitation-llms.txt
- group: other
  href: https://artifacts.apis.io/geocitation/overlays/geocitation-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/geocitation-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.geocitation.io/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.geocitation.io/en/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.geocitation.io/en/documentation/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.geocitation.io/en/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.geocitation.io/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geocitation.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geocitation.io/en/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.geocitation.io/en/login
- group: commercial
  href: https://artifacts.apis.io/geocitation/terms/geocitation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/geocitation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/geocitation/privacy/geocitation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/geocitation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/geocitation/compliance/geocitation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/geocitation-compliance.yml
created: '2026-09-10'
description: White-label AEO/GEO (Answer Engine / Generative Engine Optimization) audit API for SEO agencies and SaaS platforms. A single async REST API that runs AI-visibility/citation-gap audits and returns structured JSON with citation probabilities, entity/semantic-cluster data, E-E-A-T scores, and content recommendations.
finops:
- has_sources: true
  method: derived
  name: GEOCitation Finops
  primary_unit: seat
  service_category: ''
  slug: geocitation-finops
  template: false
image: https://www.geocitation.io/icon.svg
layout: provider
modified: '2026-09-10'
name: GEOCitation
nav: Providers
network: true
overview: 'GEOCitation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Audits API, Gdpr API, Health API, and 10 more. Tagged areas include SEO, Geo, Answer Engine Optimization, AI Search Visibility, and Content Intelligence.


  The GEOCitation catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  GEOCitation''s developer surface includes authentication, documentation, getting-started guide, pricing, support, signup flow, and 23 more developer resources.'
plans:
- name: GEOCitation Plans Pricing
  plan_count: 6
  slug: geocitation-plans-pricing
- name: GEOCitation Price Estimates
  plan_count: 0
  slug: geocitation-price-estimates
random_paper: 14
rate_limits:
- limit_count: 2
  name: GEOCitation Rate Limits
  slug: geocitation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: GEOCitation API Rules
  rule_count: 50
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 8
  slug: geocitation-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.17
  coverage:
    artifact_dirs: 32
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 56.2
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geocitation/geocitation-2026-10-11T104807.png
security:
- kind: authentication
  name: GEOCitation Authentication
  slug: geocitation-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: GEOCitation Domain Security
  slug: geocitation-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: GEOCitation Trust Center
  slug: geocitation-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Run a GEOCitation Gap-Analysis audit for a URL
  slug: geocitation-run-gap-audit
  url: https://artifacts.apis.io/geocitation/skills/geocitation-run-gap-audit.md
- name: Run a GEOCitation Market audit and retrieve the report
  slug: geocitation-run-market-audit
  url: https://artifacts.apis.io/geocitation/skills/geocitation-run-market-audit.md
slug: geocitation
tags:
- SEO
- Geo
- Answer Engine Optimization
- AI Search Visibility
- Content Intelligence
- Competitive Intelligence
- Marketing
- MarTech
- White Label
- Agency Tooling
- Web Data & Analytics
website: https://www.geocitation.io
---

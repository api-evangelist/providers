---
access_model:
  confidence: high
  label: Public
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://tadeus.net/#pricing
  - https://app.tadeus.net/signup
  - https://app.tadeus.net/api/integration/v1/swagger/?format=openapi
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The attempts API from Tadeus API — 2 operation(s) for attempts.
  name: Tadeus API Attempts API
  phrasing_intents:
  - id: attempts_list
    intent: List integration attempts
    question: Which integration attempts have been made?
  - id: attempts_read
    intent: Get one integration attempt
    question: What happened in a specific integration attempt?
  phrasing_ops: 2
  slug: tadeus-api-attempts-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The billing API from Tadeus API — 6 operation(s) for billing.
  name: Tadeus API Billing API
  phrasing_intents:
  - id: billing_balance_list
    intent: List billing balances
    question: What billing balances exist for my account?
  - id: billing_balance_read
    intent: Get a billing balance
    question: How do I look up one billing balance by ID?
  - id: billing_payments_list
    intent: List billing payments
    question: Which payments have been made against my billing?
  - id: billing_payments_read
    intent: Get a billing payment
    question: How do I fetch one billing payment by ID?
  - id: billing_transactions_list
    intent: List billing transactions
    question: What transactions have been recorded against my billing?
  - id: billing_transactions_read
    intent: Get a billing transaction
    question: How do I look up one billing transaction by ID?
  phrasing_ops: 6
  slug: tadeus-api-billing-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The campaigns API from Tadeus API — 5 operation(s) for campaigns.
  name: Tadeus API Campaigns API
  phrasing_intents:
  - id: campaigns_list
    intent: List campaigns
    question: Which campaigns have been set up in the integration?
  - id: campaigns_create
    intent: Create a campaign
    question: How do I create a new campaign from a template?
  - id: campaigns_read
    intent: Get a campaign
    question: What template and settings does a particular campaign use?
  - id: campaigns_update
    intent: Replace a campaign's settings
    question: How do I fully replace a campaign's settings with new ones?
  - id: campaigns_partial_update
    intent: Update a campaign's settings
    question: Can I change just a campaign's access type or end date?
  - id: campaigns_delete
    intent: Delete a campaign
    question: How do I delete a campaign?
  - id: campaigns_bulk_invite
    intent: Invite many participants to a campaign
    question: Can I invite a whole list of participants to a campaign at once?
  - id: campaigns_generate_insights
    intent: Generate insights for a campaign
    question: How do I trigger insights generation for a campaign?
  phrasing_ops: 9
  slug: tadeus-api-campaigns-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The insights API from Tadeus API — 6 operation(s) for insights.
  name: Tadeus API Insights API
  phrasing_intents:
  - id: insights_list
    intent: List generated insights
    question: What insights have been generated for my integrations?
  - id: insights_create
    intent: Create a generated insight
    question: How do I save a generated insight from my integration analysis?
  - id: insights_read
    intent: Get a generated insight
    question: How do I read one generated insight by its UUID?
  - id: insights_update
    intent: Replace a generated insight
    question: How do I overwrite an entire generated insight?
  - id: insights_partial_update
    intent: Edit fields of a generated insight
    question: Can I change just the executive summary of an insight?
  - id: insights_delete
    intent: Delete a generated insight
    question: How do I delete a generated insight?
  - id: insights_html
    intent: Render an insight as HTML
    question: How do I get an insight as a rendered HTML page?
  - id: insights_lexical
    intent: Get an insight in Lexical format
    question: How do I export an insight as Lexical JSON?
  phrasing_ops: 10
  slug: tadeus-api-insights-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The organisation API from Tadeus API — 2 operation(s) for organisation.
  name: Tadeus API Organisation API
  phrasing_intents:
  - id: organisation_list
    intent: List organisations
    question: Which organisations are set up in Tadeus?
  - id: organisation_read
    intent: Get an organisation
    question: How do I look up one organisation by ID?
  phrasing_ops: 2
  slug: tadeus-api-organisation-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The results API from Tadeus API — 4 operation(s) for results.
  name: Tadeus API Results API
  phrasing_intents:
  - id: results_list
    intent: List integration results
    question: What results have come back from my integrations?
  - id: results_export_export_csv
    intent: Export all results as CSV
    question: How do I download every integration result as a CSV?
  - id: results_export_export_json
    intent: Export all results as JSON
    question: Can I download all integration results as a JSON file?
  - id: results_read
    intent: Get one integration result
    question: How do I read a single integration result by its UUID?
  phrasing_ops: 4
  slug: tadeus-api-results-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The sessions API from Tadeus API — 2 operation(s) for sessions.
  name: Tadeus API Sessions API
  phrasing_intents:
  - id: sessions_list
    intent: List all sessions
    question: Which sessions are currently open?
  - id: sessions_create
    intent: Create a session
    question: How do I create a new session for a campaign?
  - id: sessions_read
    intent: Get a session
    question: What is the status of a particular session?
  - id: sessions_update
    intent: Replace a session's details
    question: How do I overwrite a session's status and attempts?
  - id: sessions_partial_update
    intent: Update a session's status or attempts
    question: Can I change just a session's status without resending the rest?
  - id: sessions_delete
    intent: Delete a session
    question: How do I delete a session?
  phrasing_ops: 6
  slug: tadeus-api-sessions-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The templates API from Tadeus API — 2 operation(s) for templates.
  name: Tadeus API Templates API
  phrasing_intents:
  - id: templates_list
    intent: List interview templates
    question: Which interview templates are available?
  - id: templates_create
    intent: Create an interview template
    question: How do I create a new interview template?
  - id: templates_read
    intent: Get an interview template
    question: What prompts and schema does a template use?
  - id: templates_update
    intent: Replace an interview template
    question: How do I overwrite an interview template's prompts?
  - id: templates_partial_update
    intent: Update parts of an interview template
    question: Can I change just the interview prompt of a template?
  - id: templates_delete
    intent: Delete an interview template
    question: How do I delete an interview template?
  phrasing_ops: 6
  slug: tadeus-api-templates-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The transcripts API from Tadeus API — 2 operation(s) for transcripts.
  name: Tadeus API Transcripts API
  phrasing_intents:
  - id: transcripts_list
    intent: List transcripts
    question: Which transcripts have been processed?
  - id: transcripts_read
    intent: Get a transcript
    question: How do I read one transcript?
  phrasing_ops: 2
  slug: tadeus-api-transcripts-api
artifact_total: 23
collections:
- collection_type: open
  name: Integration API
  slug: open-tadeus-api-integration
common:
- group: operate
  href: https://artifacts.apis.io/tadeus-api/rate-limits/tadeus-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tadeus-api-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/tadeus-api/overlays/tadeus-api-integration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tadeus-api-integration-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://tadeus.net/
- group: docs
  title: ''
  type: Documentation
  url: https://app.tadeus.net/api/integration/v1/swagger/
- group: docs
  title: ''
  type: APIReference
  url: https://app.tadeus.net/api/integration/v1/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://tadeus.net/api-examples
- group: operate
  title: ''
  type: Support
  url: https://tadeus.net/contact
- group: company
  title: ''
  type: Blog
  url: https://tadeus.net/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://tadeus.net/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://tadeus.net/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.tadeus.net/signup
- group: start
  title: ''
  type: Login
  url: https://app.tadeus.net/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tadeus.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tadeus.net/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tadeus-ai/
- group: agent
  href: https://artifacts.apis.io/tadeus-api/mcp/tadeus-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tadeus-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/tadeus-api/mcp/tadeus-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tadeus-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tadeus-api/llms/tadeus-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tadeus-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/tadeus-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/tadeus-api/authentication/tadeus-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tadeus-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/tadeus-api/conventions/tadeus-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tadeus-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/tadeus-api/errors/tadeus-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tadeus-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tadeus-api/lifecycle/tadeus-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tadeus-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tadeus-api/data-model/tadeus-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tadeus-api-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/tadeus-api/plans/tadeus-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tadeus-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tadeus-api/conformance/tadeus-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tadeus-api-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tadeus-api/conformance/tadeus-api-conformance.yml
  title: ''
  type: Compliance
  url: conformance/tadeus-api-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tadeus-api/security/tadeus-api-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tadeus-api-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tadeus-api/security/tadeus-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tadeus-api-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tadeus-api/terms/tadeus-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tadeus-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tadeus-api/privacy/tadeus-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tadeus-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tadeus-api/eligibility/tadeus-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tadeus-api-eligibility.yml
created: '2026-07-06'
description: 'Tadeus is an AI voice agent platform for workforce platforms: one agent holds real, adaptive voice conversations with every employee at scale, in their own language, and returns structured, timestamped records to the HCM, payroll, scheduling and compliance systems people already use. It works from the transcript rather than the audio and reports comprehension and engagement signals about responses rather than inferring emotion, which is the position its published EU AI Act documentation rests on. The public Integration API is a 47-operation REST surface for creating interview templates and campaigns, inviting participants individually or in bulk, creating anonymous sessions, and retrieving transcripts, structured results with per-response quality signals, and cross-session AI insights. Tadeus went generally available on 14 July 2026 and also ships a hosted, first-party MCP server so agents can commission interviews and query results as tool calls.'
finops:
- has_sources: true
  method: derived
  name: Tadeus API Finops
  primary_unit: subscription
  service_category: ''
  slug: tadeus-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tadeus-api.png
layout: provider
mcp_servers:
- description: Tadeus publishes a first-party, hosted, remote MCP server that lets any MCP-compatible agent (Claude and others) commission real voice interview campaigns with people, monitor them, search the resulti
  name: Tadeus MCP
  slug: tadeus-mcp
modified: '2026-08-11'
name: Tadeus API
nav: Providers
network: true
overview: 'Tadeus API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Attempts API, Billing API, Campaigns API, and 6 more. Tagged areas include Voice AI, Research, Interviews, Workforce, and Human Resources.


  The Tadeus API catalog on APIs.io includes 1 Spectral governance ruleset.


  Tadeus API''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Tadeus API Plans Pricing
  plan_count: 3
  slug: tadeus-api-plans-pricing
- name: Tadeus API Price Estimates
  plan_count: 0
  slug: tadeus-api-price-estimates
random_paper: 5
rate_limits:
- limit_count: 0
  name: Tadeus API Rate Limits
  slug: tadeus-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Tadeus API API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: tadeus-api-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 18.8
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.41
  coverage:
    artifact_dirs: 33
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 51.9
    developer_ergonomics: 48.3
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 49.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tadeus-api/tadeus-api-2026-08-17T082242.png
security:
- kind: authentication
  name: Tadeus API Authentication
  slug: tadeus-api-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Tadeus API Domain Security
  slug: tadeus-api-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tadeus API Vulnerability Disclosure
  slug: tadeus-api-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Tadeus API Trust Center
  slug: tadeus-api-trust-center
  summary_line: count, audited, claimed, note
skill_count: 3
skills:
- name: tadeus-api-run-anonymous-pulse
  slug: tadeus-api-run-anonymous-pulse
  url: https://artifacts.apis.io/tadeus-api/skills/tadeus-api-run-anonymous-pulse.md
- name: tadeus-api-run-interview-campaign
  slug: tadeus-api-run-interview-campaign
  url: https://artifacts.apis.io/tadeus-api/skills/tadeus-api-run-interview-campaign.md
- name: tadeus-api-synthesize-campaign-insights
  slug: tadeus-api-synthesize-campaign-insights
  url: https://artifacts.apis.io/tadeus-api/skills/tadeus-api-synthesize-campaign-insights.md
slug: tadeus-api
tags:
- Voice AI
- Research
- Interviews
- Workforce
- Human Resources
- Conversational AI
- Employee Experience
- AI Agents
- MCP
- EU AI Act
- Compliance
- Employee Engagement
website: https://tadeus.net/
---

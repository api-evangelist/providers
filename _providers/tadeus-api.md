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
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The attempts API from Tadeus API — 2 operation(s) for attempts.
  name: Tadeus API Attempts API
  slug: tadeus-api-attempts-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The billing API from Tadeus API — 6 operation(s) for billing.
  name: Tadeus API Billing API
  slug: tadeus-api-billing-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The campaigns API from Tadeus API — 5 operation(s) for campaigns.
  name: Tadeus API Campaigns API
  slug: tadeus-api-campaigns-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The insights API from Tadeus API — 6 operation(s) for insights.
  name: Tadeus API Insights API
  slug: tadeus-api-insights-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The organisation API from Tadeus API — 2 operation(s) for organisation.
  name: Tadeus API Organisation API
  slug: tadeus-api-organisation-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The results API from Tadeus API — 4 operation(s) for results.
  name: Tadeus API Results API
  slug: tadeus-api-results-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The sessions API from Tadeus API — 2 operation(s) for sessions.
  name: Tadeus API Sessions API
  slug: tadeus-api-sessions-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The templates API from Tadeus API — 2 operation(s) for templates.
  name: Tadeus API Templates API
  slug: tadeus-api-templates-api
- baseURL: https://app.tadeus.net/api/integration/v1
  baseurl_source: declared
  description: The transcripts API from Tadeus API — 2 operation(s) for transcripts.
  name: Tadeus API Transcripts API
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
  schema_version: 0.42.1
  scored_at: '2026-12-20'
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
- name: tadeus-api-run-interview-campaign
  slug: tadeus-api-run-interview-campaign
- name: tadeus-api-synthesize-campaign-insights
  slug: tadeus-api-synthesize-campaign-insights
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

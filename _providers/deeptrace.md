---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.deeptrace.com
  baseurl_source: declared
  description: AI-powered conversational interface over your production systems.
  name: Deeptrace Chat API
  phrasing_intents:
  - id: sendChatMessage
    intent: Ask a question and get an AI response
    question: How do I ask Deeptrace a question about a production alert?
  - id: getChat
    intent: Get a chat's full conversation
    question: What did the AI say in a particular chat?
  - id: listChats
    intent: List my team's chats
    question: Which chats have I worked on?
  phrasing_ops: 3
  slug: deeptrace-chat-api
- baseURL: https://api.deeptrace.com
  baseurl_source: declared
  description: Trigger and retrieve asynchronous root-cause investigations.
  name: Deeptrace Investigations API
  phrasing_intents:
  - id: triggerInvestigation
    intent: Start a new investigation
    question: How do I kick off a new investigation into a production issue?
  - id: getInvestigation
    intent: Get an investigation's status and results
    question: Has my investigation finished, and what did it find?
  phrasing_ops: 2
  slug: deeptrace-investigations-api
artifact_total: 11
collections:
- collection_type: open
  name: Deeptrace REST Chat API
  slug: open-deeptrace-chat-api
- collection_type: open
  name: Deeptrace REST Chat Investigations API
  slug: open-deeptrace-investigations-api
common:
- group: commercial
  href: https://artifacts.apis.io/deeptrace/plans/deeptrace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deeptrace-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://deeptrace.com/blog
- group: other
  href: https://artifacts.apis.io/deeptrace/capabilities/deeptrace-capability-edges.yml
  title: Deeptrace Business Capability Map
  type: CapabilityMap
  url: capabilities/deeptrace-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://deeptrace.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deeptrace.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.deeptrace.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.deeptrace.com/integrations
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.deeptrace.com
- group: commercial
  title: ''
  type: Pricing
  url: https://deeptrace.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.deeptrace.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.deeptrace.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deeptrace.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deeptrace.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deeptrace.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.deeptrace.com/changelog
- group: auth
  href: https://artifacts.apis.io/deeptrace/authentication/deeptrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deeptrace-authentication.yml
- group: design
  href: https://artifacts.apis.io/deeptrace/conventions/deeptrace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deeptrace-conventions.yml
- group: design
  href: https://artifacts.apis.io/deeptrace/errors/deeptrace-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/deeptrace-error-codes.yml
- group: design
  href: https://artifacts.apis.io/deeptrace/lifecycle/deeptrace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deeptrace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deeptrace/conformance/deeptrace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deeptrace-conformance.yml
- group: design
  href: https://artifacts.apis.io/deeptrace/data-model/deeptrace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deeptrace-data-model.yml
- group: agent
  href: https://artifacts.apis.io/deeptrace/mcp/deeptrace-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/deeptrace-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deeptrace/llms/deeptrace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deeptrace-llms.txt
- group: auth
  href: https://artifacts.apis.io/deeptrace/security/deeptrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deeptrace-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/deeptrace/changelog/deeptrace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deeptrace-changelog.yml
- group: agent
  href: https://artifacts.apis.io/deeptrace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deeptrace-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/deeptraceai
- group: commercial
  href: https://artifacts.apis.io/deeptrace/terms/deeptrace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deeptrace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deeptrace/privacy/deeptrace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deeptrace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deeptrace/eligibility/deeptrace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deeptrace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deeptrace/ai-preferences/deeptrace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deeptrace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deeptrace/data-license/deeptrace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deeptrace-data-license.yml
created: '2026-07-17'
description: Deeptrace is an AI SRE (site reliability engineering) agent that automatically investigates and root-causes production alerts by reasoning across logs, traces, metrics, and code. It triages and prioritizes alerts, produces evidence-backed root cause analyses in a couple of minutes, answers natural-language questions about production from Slack or the web app, and can auto-generate remediation such as pull requests and GitHub Actions. Deeptrace connects to the existing toolchain — Datadog, Grafana, New Relic, Sentry, Honeycomb, Coralogix, AWS CloudWatch, PagerDuty, GitHub, Linear, and Slack — to cut mean time to resolution. It exposes a REST API to trigger investigations, poll results, and drive AI chat programmatically. Founded 2025 and backed by Felicis, Matrix, and Y Combinator.
finops:
- has_sources: true
  method: derived
  name: Deeptrace Finops
  primary_unit: ''
  service_category: ''
  slug: deeptrace-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deeptrace.png
layout: provider
modified: '2026-10-06'
name: Deeptrace
nav: Providers
network: true
overview: 'Deeptrace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Chat API and Investigations API. Tagged areas include Company, AIOps, Site Reliability Engineering, Observability, and Incident Management.


  The Deeptrace catalog on APIs.io includes 1 Spectral governance ruleset.


  Deeptrace''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, changelog, and 26 more developer resources.'
plans:
- name: Deeptrace Plans Pricing
  plan_count: 2
  slug: deeptrace-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Deeptrace API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: deeptrace-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.25
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 56.8
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 49.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deeptrace/deeptrace-2026-07-25T211610.png
security:
- kind: authentication
  name: Deeptrace Authentication
  slug: deeptrace-authentication
  summary_line: apiKey/http-bearer · 2 schemes
- kind: domain-security
  name: Deeptrace Domain Security
  slug: deeptrace-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: Ask Deeptrace about production and continue the conversation
  slug: deeptrace-chat
  url: https://artifacts.apis.io/deeptrace/skills/deeptrace-chat.md
- name: Trigger a Deeptrace investigation and poll for the root cause
  slug: deeptrace-investigate-and-poll
  url: https://artifacts.apis.io/deeptrace/skills/deeptrace-investigate-and-poll.md
slug: deeptrace
tags:
- Company
- AIOps
- Site Reliability Engineering
- Observability
- Incident Management
- Root Cause Analysis
- Monitoring
- DevOps
- AI Agents
website: https://deeptrace.com
---

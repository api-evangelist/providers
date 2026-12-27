---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://app.quivly.ai
  baseurl_source: declared
  description: HTTP API for pushing product usage events (customer ID, metric key, value, optional timestamp, granularity and properties) into Quivly in batches, authenticated with an organization API key as a beare
  name: Quivly Usage Push API
  slug: quivly-ai-api
- description: 'Hosted remote (Streamable HTTP) MCP server that lets MCP-capable AI clients such as Claude, ChatGPT, Cursor and VS Code query a Quivly organization''s customer profiles, health scores, revenue, usage, '
  name: Quivly MCP Server
  slug: quivly-mcp-server
- description: Public documentation-search MCP server on the Quivly docs site (search, read-only docs filesystem query, and docs feedback tools); no authentication, covers public docs only.
  name: Quivly Docs MCP
  slug: quivly-docs-mcp
artifact_total: 34
common:
- group: operate
  href: https://artifacts.apis.io/quivly-ai/rate-limits/quivly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quivly-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quivly-ai/plans/quivly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quivly-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quivly-ai/rules/quivly-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/quivly-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/quivly-ai/json-ld/quivly-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quivly-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/quivly-ai/vocabulary/quivly-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quivly-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quivly-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quivly-ai/data-model/quivly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quivly-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/quivly-ai/changelog/quivly-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quivly-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/quivly-ai/conventions/quivly-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/quivly-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/quivly-ai/conventions/quivly-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quivly-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mycroft.io/quivly
- group: auth
  href: https://artifacts.apis.io/quivly-ai/authentication/quivly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quivly-ai-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.quivly.ai/updates/releases/2026-12-13-migrate-legacy-health-calculation-calls.md
- group: design
  href: https://artifacts.apis.io/quivly-ai/lifecycle/quivly-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quivly-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quivly-ai/errors/quivly-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/quivly-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/quivly-ai/conformance/quivly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quivly-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quivly-ai/llms/quivly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quivly-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/quivly-ai/a2a/quivly-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/quivly-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/quivly-ai/mcp/quivly-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/quivly-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/quivly-ai/well-known/quivly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quivly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quivly-ai/hosts/quivly-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quivly-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/quivly-ai/integrations/quivly-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quivly-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quivly-ai/vendors/quivly-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quivly-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quivly.ai/
- group: auth
  href: https://artifacts.apis.io/quivly-ai/security/quivly-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quivly-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quivly-ai/security/quivly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quivly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quivly.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quivly.ai/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.quivly.ai/quickstart-admin
- group: docs
  title: ''
  type: APIReference
  url: https://docs.quivly.ai/integrations/product-usage/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.quivly.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.quivly.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quivly.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quivly.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quivly.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quivly
- group: start
  title: ''
  type: Login
  url: https://app.quivly.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quivly
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.mycroft.io/quivly
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.quivly.ai/mcp
  - status: 401
    url: https://app.quivly.ai/mcp
  - status: 401
    url: https://app.quivly.ai/api/graphql
  - status: 200
    url: https://www.quivly.ai/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Quivly (Quivly, Inc., Y Combinator-backed) is an AI workforce for post-sales and customer success teams in usage-based SaaS: it unifies customer context from CRM, billing, product usage, calls, support and Slack, scores account health, and runs agents and skills that handle onboarding, risk, expansion and renewal work with human-in-the-loop approvals. Developers reach it through a hosted, OAuth-protected remote MCP server for organization-scoped customer research and supported changes, and through an HTTP Usage Push API that ingests product usage events with an organization API key.'
image: https://app.quivly.ai/logo-quivly.webp
json_schemas:
- name: PostApiV1UsageEventsRequest
  property_count: 1
  slug: quivly-ai-post-api-v1-usage-events-request
- name: PostApiV1UsageEventsResponse
  property_count: 2
  slug: quivly-ai-post-api-v1-usage-events-response
jsonld:
- class_count: 2
  name: Quivly Ai Context
  property_count: 3
  slug: quivly-ai-context
layout: provider
mcp_servers:
- description: 'Hosted remote (Streamable HTTP) MCP server giving MCP-capable AI clients organization-scoped access to Quivly customer data (profiles, health, revenue, usage, calls, tickets, notebooks, projects) and '
  name: Quivly MCP Server
  slug: quivly-mcp-server
modified: '2026-12-23'
name: Quivly
nav: Providers
network: true
overview: 'Quivly is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Usage Push API, and 2 more. Tagged areas include Customer Success, AI Agents, Post-Sales, Customer Health, and Product Usage.


  The Quivly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quivly''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Quivly Plans Pricing
  plan_count: 3
  slug: quivly-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Quivly Rate Limits
  slug: quivly-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Quivly API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: quivly-ai-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 12.1
      score: 22.7
      weight: 0.15
    base: 50.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 43.6
    discoverability: 80.0
    operational_transparency: 69.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Quivly Authentication
  slug: quivly-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Quivly Domain Security
  slug: quivly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Quivly Trust Center
  slug: quivly-ai-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 21
skills:
- name: account-360
  slug: quivly-ai-account-360
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-account-360.md
- name: advocacy-finder
  slug: quivly-ai-advocacy-finder
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-advocacy-finder.md
- name: at-risk-report
  slug: quivly-ai-at-risk-report
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-at-risk-report.md
- name: champion-change
  slug: quivly-ai-champion-change
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-champion-change.md
- name: churn-save-plan
  slug: quivly-ai-churn-save-plan
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-churn-save-plan.md
- name: customer-health-review
  slug: quivly-ai-customer-health-review
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-customer-health-review.md
- name: escalation-brief
  slug: quivly-ai-escalation-brief
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-escalation-brief.md
- name: expansion-scan
  slug: quivly-ai-expansion-scan
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-expansion-scan.md
- name: health-drop-diagnosis
  slug: quivly-ai-health-drop-diagnosis
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-health-drop-diagnosis.md
- name: inbox-triage
  slug: quivly-ai-inbox-triage
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-inbox-triage.md
- name: kickoff-prep
  slug: quivly-ai-kickoff-prep
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-kickoff-prep.md
- name: meeting-prep
  slug: quivly-ai-meeting-prep
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-meeting-prep.md
- name: onboarding-stall
  slug: quivly-ai-onboarding-stall
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-onboarding-stall.md
- name: portfolio-digest
  slug: quivly-ai-portfolio-digest
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-portfolio-digest.md
- name: post-call-followup
  slug: quivly-ai-post-call-followup
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-post-call-followup.md
- name: qbr-prep
  slug: quivly-ai-qbr-prep
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-qbr-prep.md
- name: renewal-forecast
  slug: quivly-ai-renewal-forecast
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-renewal-forecast.md
- name: renewal-risk
  slug: quivly-ai-renewal-risk
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-renewal-risk.md
- name: sales-handoff
  slug: quivly-ai-sales-handoff
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-sales-handoff.md
- name: ticket-pulse
  slug: quivly-ai-ticket-pulse
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-ticket-pulse.md
- name: usage-drop-investigation
  slug: quivly-ai-usage-drop-investigation
  url: https://artifacts.apis.io/quivly-ai/skills/quivly-ai-usage-drop-investigation.md
slug: quivly-ai
tags:
- Customer Success
- AI Agents
- Post-Sales
- Customer Health
- Product Usage
- MCP
- Integration
- Company
website: https://www.quivly.ai/
---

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
  band: agent-ready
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Superscribe Agentic Access
  operation_count: 29
  slug: superscribe-io-agentic-access
  summary_line: 29 operations · 15 acting
api_count: 1
apis:
- baseURL: https://superscribe.io/api/v1
  baseurl_source: declared
  description: 'Notes of calls on your company''s lines that your company can read, for a company key (scope `company:read`), made by the company''s owner or an admin on the dashboard''s API page while Company calls is '
  name: Superscribe Company calls API
  slug: superscribe-io-company-calls-api
- baseURL: https://superscribe.io/api/v1
  baseurl_source: declared
  description: Phone calls, meetings and dictations with their transcripts.
  name: Superscribe Recordings API
  slug: superscribe-io-recordings-api
- baseURL: https://superscribe.io/api/v1
  baseurl_source: declared
  description: Usage counts for a date range.
  name: Superscribe Reports API
  slug: superscribe-io-reports-api
- baseURL: https://superscribe.io/api/v1
  baseurl_source: declared
  description: 'Superscribe calls your HTTPS URL when something happens in your account. Create webhooks here with your API key, or in the dashboard. **Events** - `recording.completed`: a phone call, meeting or dicta'
  name: Superscribe Webhooks API
  slug: superscribe-io-webhooks-api
- baseURL: https://superscribe.io/api/v1
  baseurl_source: declared
  description: 'The time blocks your reports bill, and changes to them: through the same code as the dashboard, one batch applies whole or not at all, a dry run shows billed time before and after, and every change ca'
  name: Superscribe Work log API
  slug: superscribe-io-work-log-api
artifact_total: 20
asyncapis:
- description: ''
  name: Superscribe Io Webhooks
  slug: superscribe-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/superscribe-io/agentic-access/superscribe-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superscribe-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/superscribe-io/plans/superscribe-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superscribe-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superscribe-io/rules/superscribe-io-rules.yml
  title: ''
  type: Spectral
  url: rules/superscribe-io-rules.yml
- group: design
  href: https://artifacts.apis.io/superscribe-io/json-ld/superscribe-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superscribe-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/superscribe-io/vocabulary/superscribe-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superscribe-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/superscribe-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/superscribe-io/asyncapi/superscribe-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/superscribe-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/superscribe-io/data-model/superscribe-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superscribe-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://superscribe.io/.well-known/security-policy.txt
- group: design
  href: https://artifacts.apis.io/superscribe-io/errors/superscribe-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superscribe-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superscribe-io/conformance/superscribe-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superscribe-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superscribe-io/llms/superscribe-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superscribe-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/superscribe-io/well-known/superscribe-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/superscribe-io-security.txt
- group: agent
  href: https://artifacts.apis.io/superscribe-io/well-known/superscribe-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superscribe-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/superscribe-io/hosts/superscribe-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superscribe-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superscribe.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superscribe.io/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://superscribe.io/pricing
- group: start
  title: ''
  type: Login
  url: https://superscribe.io/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://superscribe.io/developers
- group: company
  title: ''
  type: Blog
  url: https://superscribe.io/blog/
- group: auth
  href: https://artifacts.apis.io/superscribe-io/authentication/superscribe-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superscribe-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/superscribe-io/security/superscribe-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superscribe-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/superscribe-io/security/superscribe-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superscribe-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superscribe.io/
- group: docs
  title: ''
  type: Documentation
  url: https://superscribe.io/api/docs
created: '2026-12-25'
description: Superscribe provides an AI-powered call notes application for iPhone and Android, automatically transcribing and summarizing phone calls and meetings. The service integrates with Pipedrive to create tasks, meetings, and contacts, and offers a REST API, webhooks, and MCP server for developers to build custom workflows. It targets agents, recruiters, consultants, and brokers seeking to capture call insights without manual effort.
image: https://superscribe.io/og-image.jpg?v=16
json_schemas:
- name: CompanyCallNote
  property_count: 20
  slug: superscribe-io-company-call-note
- name: Recording
  property_count: 20
  slug: superscribe-io-recording
- name: UsageReport
  property_count: 10
  slug: superscribe-io-usage-report
- name: WebhookInput
  property_count: 6
  slug: superscribe-io-webhook-input
- name: Webhook
  property_count: 16
  slug: superscribe-io-webhook
- name: WorklogResult
  property_count: 5
  slug: superscribe-io-worklog-result
jsonld:
- class_count: 23
  name: Superscribe Io Context
  property_count: 114
  slug: superscribe-io-context
layout: provider
modified: '2026-12-25'
name: Superscribe
nav: Providers
network: true
overview: 'Superscribe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Company calls API, Recordings API, Reports API, and 2 more. Tagged areas include Company, Artificial Intelligence, Call Notes, Productivity, and Mobile.


  The Superscribe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Superscribe''s developer surface includes pricing, engineering blog, authentication, documentation, and 22 more developer resources.'
plans:
- name: Superscribe Plans Pricing
  plan_count: 4
  slug: superscribe-io-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Superscribe API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 10
  slug: superscribe-io-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 34.3
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Superscribe Authentication
  slug: superscribe-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Superscribe Domain Security
  slug: superscribe-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Superscribe Vulnerability Disclosure
  slug: superscribe-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: superscribe-io-update-time-block
  slug: superscribe-io-update-time-block
  url: https://artifacts.apis.io/superscribe-io/skills/superscribe-io-update-time-block.md
slug: superscribe-io
tags:
- Company
- Artificial Intelligence
- Call Notes
- Productivity
- Mobile
website: https://superscribe.io/
---

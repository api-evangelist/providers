---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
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
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Penciled Agentic Access
  operation_count: 10
  slug: penciled-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Agents API from Penciled, for agents.
  name: Penciled Agents API
  slug: penciled-agents-api
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Call API from Penciled, for call.
  name: Penciled Call API
  slug: penciled-call-api
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Calls API from Penciled, for calls.
  name: Penciled Calls API
  slug: penciled-calls-api
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Outcomes API from Penciled, for outcomes.
  name: Penciled Outcomes API
  slug: penciled-outcomes-api
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Patients API from Penciled, for patients.
  name: Penciled Patients API
  slug: penciled-patients-api
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Variables API from Penciled, for variables.
  name: Penciled Variables API
  slug: penciled-variables-api
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Waitlist API from Penciled, for waitlist.
  name: Penciled Waitlist API
  slug: penciled-waitlist-api
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Waitlist Runs API from Penciled, for waitlist runs.
  name: Penciled Waitlist Runs API
  slug: penciled-waitlist-runs-api
- baseURL: https://api.penciled.com
  baseurl_source: declared
  description: The Waitlistruns API from Penciled, for waitlistruns.
  name: Penciled Waitlistruns API
  slug: penciled-waitlistruns-api
artifact_total: 24
asyncapis:
- description: ''
  name: Penciled Webhooks
  slug: penciled-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/penciled/well-known/penciled-onboarding-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/penciled-onboarding-security.txt
- group: build
  href: https://artifacts.apis.io/penciled/mcp/penciled-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/penciled-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/penciled/mcp/penciled-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/penciled-mcp.yml
- group: agent
  href: https://artifacts.apis.io/penciled/agentic-access/penciled-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/penciled-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/penciled/plans/penciled-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/penciled-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/penciled/rules/penciled-rules.yml
  title: ''
  type: Spectral
  url: rules/penciled-rules.yml
- group: design
  href: https://artifacts.apis.io/penciled/json-ld/penciled-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/penciled-context.jsonld
- group: design
  href: https://artifacts.apis.io/penciled/vocabulary/penciled-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/penciled-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/penciled/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/penciled/asyncapi/penciled-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/penciled-webhooks.yml
- group: design
  href: https://artifacts.apis.io/penciled/data-model/penciled-data-model.yml
  title: ''
  type: DataModel
  url: data-model/penciled-data-model.yml
- group: design
  href: https://artifacts.apis.io/penciled/conventions/penciled-conventions.yml
  title: ''
  type: Conventions
  url: conventions/penciled-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.penciled.com/
- group: auth
  href: https://artifacts.apis.io/penciled/security/penciled-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/penciled-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/penciled/authentication/penciled-authentication.yml
  title: ''
  type: Authentication
  url: authentication/penciled-authentication.yml
- group: design
  href: https://artifacts.apis.io/penciled/errors/penciled-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/penciled-problem-types.yml
- group: design
  href: https://artifacts.apis.io/penciled/conformance/penciled-conformance.yml
  title: ''
  type: Conformance
  url: conformance/penciled-conformance.yml
- group: agent
  href: https://artifacts.apis.io/penciled/llms/penciled-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penciled-llms.txt
- group: other
  href: https://artifacts.apis.io/penciled/a2a/penciled-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/penciled-a2a.yml
- group: agent
  href: https://artifacts.apis.io/penciled/well-known/penciled-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penciled-well-known.yml
- group: other
  href: https://artifacts.apis.io/penciled/hosts/penciled-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/penciled-hosts.yml
- group: build
  href: https://artifacts.apis.io/penciled/integrations/penciled-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/penciled-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/penciled/vendors/penciled-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/penciled-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.penciled.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.penciled.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.penciled.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.penciled.com/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.penciled.com/api-reference/introduction#authentication
- group: design
  title: ''
  type: Webhooks
  url: https://docs.penciled.com/payloads
- group: company
  title: ''
  type: Blog
  url: https://blog.penciled.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.penciled.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.penciled.com/legal/terms
- group: start
  title: ''
  type: Login
  url: https://app.penciled.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@penciled.com
- group: other
  title: ''
  type: CaseStudies
  url: https://www.penciled.com/case-studies
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.penciled.com/legal/terms
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.penciled.com/legal/baa
- group: auth
  href: https://artifacts.apis.io/penciled/security/penciled-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penciled-domain-security.yml
created: '2026-12-23'
description: 'Penciled (Y Combinator-backed) builds an AI front office for physical therapy clinics on WebPT: AI that texts patients for scheduling, books initial evaluations and follow-ups, increases plan-of-care completion and auto-fills cancellations from a waitlist. Its developer API, documented at docs.penciled.com, exposes generative voice AI agents for healthcare: place outbound patient calls, read call outcomes, transcripts and recordings, list agents and their variables, and read patients, the waitlist and waitlist runs, with signed webhooks for call, patient and waitlist-run events.'
json_schemas:
- name: Call
  property_count: 12
  slug: penciled-call
- name: Patient
  property_count: 0
  slug: penciled-patient
- name: WaitlistRun
  property_count: 0
  slug: penciled-waitlist-run
jsonld:
- class_count: 4
  name: Penciled Context
  property_count: 35
  slug: penciled-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.penciled.com; 3 tools listed.
  name: Penciled API Docs MCP
  slug: penciled-api-docs
modified: '2026-12-23'
name: Penciled
nav: Providers
network: true
overview: 'Penciled publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Call API, Calls API, and 6 more. Tagged areas include Healthcare, Physical Therapy, AI Scheduling, Voice AI, and Patient Communication.


  The Penciled catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Penciled''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 31 more developer resources.'
plans:
- name: Penciled Plans Pricing
  plan_count: 4
  slug: penciled-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Penciled Rate Limits
  slug: penciled-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Penciled API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: penciled-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 12.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.97
  coverage:
    artifact_dirs: 26
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 48.3
    discoverability: 81.7
    operational_transparency: 16.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Penciled Authentication
  slug: penciled-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Penciled Domain Security
  slug: penciled-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Penciled Trust Center
  slug: penciled-trust-center
  summary_line: HIPAA
skill_count: 2
skills:
- name: penciled-call-lifecycle
  slug: penciled-call-lifecycle
  url: https://artifacts.apis.io/penciled/skills/penciled-call-lifecycle.md
- name: penciled-waitlist-runs
  slug: penciled-waitlist-runs
  url: https://artifacts.apis.io/penciled/skills/penciled-waitlist-runs.md
slug: penciled
tags:
- Healthcare
- Physical Therapy
- AI Scheduling
- Voice AI
- Patient Communication
- WebPT Integration
- Webhook
website: https://www.penciled.com/
---

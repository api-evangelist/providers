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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'REST API (v1) to call and text leads from your own software: create and manage leads, trigger calls to your sales team, list calls, send and schedule SMS, read SMS conversations, and manage client (su'
  name: Callingly API
  slug: callingly-api
- description: Hosted remote MCP server (OAuth) that lets AI agents such as Claude, ChatGPT, Cursor and n8n get sales leads on the phone through Callingly. The endpoint answers 401 to anonymous requests.
  name: Callingly MCP Server
  slug: callingly-mcp-server
- baseURL: https://api.callingly.com
  baseurl_source: declared
  description: 'Callingly API as documented publicly: 42 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: Callingly API
  slug: callingly-com-api
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/callingly-com/plans/callingly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callingly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callingly-com/rules/callingly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/callingly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/callingly-com/json-ld/callingly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callingly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/callingly-com/vocabulary/callingly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callingly-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/callingly-com/data-model/callingly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callingly-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/callingly-com/components/callingly-com-components.yml
  title: ''
  type: Components
  url: components/callingly-com-components.yml
- group: design
  href: https://artifacts.apis.io/callingly-com/conventions/callingly-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callingly-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/callingly-com/authentication/callingly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callingly-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/callingly-com/lifecycle/callingly-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callingly-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callingly-com/conformance/callingly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callingly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/callingly-com/llms/callingly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callingly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/callingly-com/mcp/callingly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callingly-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/callingly-com/well-known/callingly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callingly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/callingly-com/hosts/callingly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callingly-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/callingly-com/integrations/callingly-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/callingly-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/callingly-com/vendors/callingly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callingly-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callingly-com/security/callingly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callingly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callingly-com/security/callingly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callingly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callingly.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://callingly.com/features/api
- group: agent
  title: ''
  type: MCP
  url: https://callingly.com/features/mcp
- group: operate
  title: ''
  type: Support
  url: https://help.callingly.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.callingly.com/category/7-getting-started
- group: company
  title: ''
  type: Blog
  url: https://callingly.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://callingly.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://callingly.com/register
- group: start
  title: ''
  type: Login
  url: https://callingly.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callingly.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callingly.com/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://callingly.com/acceptable-use-policy
- group: auth
  title: ''
  type: Security
  url: https://callingly.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.callingly.com/
- group: build
  title: ''
  type: Integrations
  url: https://callingly.com/integrations
- group: operate
  title: ''
  type: Contact
  url: https://callingly.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/callingly
- group: commercial
  href: https://artifacts.apis.io/callingly-com/terms/callingly-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callingly-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callingly-com/privacy/callingly-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callingly-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callingly-com/eligibility/callingly-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callingly-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/callingly-com/ai-preferences/callingly-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/callingly-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/callingly-com/data-license/callingly-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/callingly-com-data-license.yml
created: '2026-11-03'
description: 'Callingly is speed-to-lead software for sales teams: its AI calls and texts new inbound leads back within seconds, automating lead response so sales reps reach prospects first. The platform offers intelligent lead routing, local presence dialing, call recording, transcriptions and AI call summaries, warm transfer to agents or teams, and integrations with CRMs and marketing tools. Callingly publishes an API to trigger calls and SMS from your own application and a remote MCP server (api.callingly.com/mcp) for AI agents, serving industries such as insurance, mortgage, real estate, auto and home services.'
finops:
- has_sources: true
  method: derived
  name: Callingly Finops
  primary_unit: subscription
  service_category: ''
  slug: callingly-com-finops
  template: false
image: https://callingly.com/img/pricing/cropped-Callingly_Logomark_FullColor2-192x192.png
json_schemas:
- name: GetV1CallsCallidResponse
  property_count: 35
  slug: callingly-com-get-v1-calls-callid-response
- name: GetV1LeadsIdResponse
  property_count: 20
  slug: callingly-com-get-v1-leads-id-response
- name: GetV1LeadsResponse
  property_count: 20
  slug: callingly-com-get-v1-leads-response
- name: GetV1TeamsIdResponse
  property_count: 20
  slug: callingly-com-get-v1-teams-id-response
- name: GetV1WebhooksIdResponse
  property_count: 15
  slug: callingly-com-get-v1-webhooks-id-response
- name: PostV1TeamsRequest
  property_count: 15
  slug: callingly-com-post-v1-teams-request
jsonld:
- class_count: 41
  name: Callingly Com Context
  property_count: 127
  slug: callingly-com-context
layout: provider
mcp_servers:
- description: Official hosted remote MCP server from Callingly that lets AI agents place dispatch and AI calls, send and schedule SMS, schedule callbacks, enroll leads in sequences, read recordings and reports, and
  name: Callingly MCP Server
  slug: callingly-mcp-server
modified: '2026-11-03'
name: Callingly
nav: Providers
network: true
overview: 'Callingly is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Lead Response, Speed To Lead, and Telephony.


  The Callingly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Callingly''s developer surface includes authentication, support, getting-started guide, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Callingly Plans Pricing
  plan_count: 5
  slug: callingly-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Callingly Rate Limits
  slug: callingly-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Callingly API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 2
  slug: callingly-com-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 20.4
      score: 26.5
      weight: 0.15
    base: 48.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.16
  coverage:
    artifact_dirs: 36
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 48.8
    discoverability: 80.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callingly-com/callingly-com-2026-12-08T195222.png
security:
- kind: authentication
  name: Callingly Authentication
  slug: callingly-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Callingly Domain Security
  slug: callingly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Callingly Vulnerability Disclosure
  slug: callingly-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: callingly-com
tags:
- Company
- Sales
- Lead Response
- Speed To Lead
- Telephony
- SMS
- AI Voice Agents
- MCP
website: https://callingly.com/
---

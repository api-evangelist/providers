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
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Convo Agentic Access
  operation_count: 20
  slug: itsconvo-com-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- baseURL: https://www.itsconvo.com
  baseurl_source: declared
  description: Key points, coaching feedback, answers and follow-up emails. Feedback, query and email use AI credits from your monthly budget. Key points are free.
  name: Convo AI Generation API
  slug: itsconvo-com-ai-generation-api
- baseURL: https://www.itsconvo.com
  baseurl_source: declared
  description: Upcoming events from your connected Google or Outlook calendar
  name: Convo Calendar API
  slug: itsconvo-com-calendar-api
- baseURL: https://www.itsconvo.com
  baseurl_source: declared
  description: 'Convo Memory: the people you meet, their briefings and open action items (Professional and Enterprise, with Memory enabled)'
  name: Convo Contacts API
  slug: itsconvo-com-contacts-api
- baseURL: https://www.itsconvo.com
  baseurl_source: declared
  description: List, read, rename, share and delete your recorded calls
  name: Convo Conversations API
  slug: itsconvo-com-conversations-api
- baseURL: https://www.itsconvo.com
  baseurl_source: declared
  description: Your profile, plan and AI usage
  name: Convo User API
  slug: itsconvo-com-user-api
- baseURL: https://www.itsconvo.com
  baseurl_source: declared
  description: Signed POST requests to your URL when something happens in Convo (Professional and Enterprise)
  name: Convo Webhooks API
  slug: itsconvo-com-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Itsconvo Com Webhooks
  slug: itsconvo-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/itsconvo-com/capabilities/itsconvo-com-capability-edges.yml
  title: Convo Business Capability Map
  type: CapabilityMap
  url: capabilities/itsconvo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/itsconvo-com/agentic-access/itsconvo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itsconvo-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/itsconvo-com/rate-limits/itsconvo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/itsconvo-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/itsconvo-com/plans/itsconvo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itsconvo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/itsconvo-com/rules/itsconvo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/itsconvo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/itsconvo-com/json-ld/itsconvo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itsconvo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/itsconvo-com/vocabulary/itsconvo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itsconvo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/itsconvo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/itsconvo-com/asyncapi/itsconvo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/itsconvo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/itsconvo-com/data-model/itsconvo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itsconvo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/itsconvo-com/conventions/itsconvo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/itsconvo-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.itsconvo.com/features/privacy-compliance
- group: auth
  href: https://artifacts.apis.io/itsconvo-com/authentication/itsconvo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itsconvo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/itsconvo-com/errors/itsconvo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/itsconvo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/itsconvo-com/conformance/itsconvo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itsconvo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/itsconvo-com/llms/itsconvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itsconvo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/itsconvo-com/mcp/itsconvo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/itsconvo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/itsconvo-com/well-known/itsconvo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itsconvo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/itsconvo-com/hosts/itsconvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itsconvo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/itsconvo-com/vendors/itsconvo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itsconvo-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/itsconvo
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.itsconvo.com/index.mdx
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.itsconvo.com\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.itsconvo.com/api-reference
- group: auth
  href: https://artifacts.apis.io/itsconvo-com/security/itsconvo-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/itsconvo-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/itsconvo-com/security/itsconvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itsconvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.itsconvo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.itsconvo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.itsconvo.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.itsconvo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.itsconvo.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.itsconvo.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.itsconvo.com/help-center
created: '2026-11-12'
description: Convo is an AI-powered real‑time sales assistant and coach that listens to live sales calls, captures buying signals, handles objections instantly, and provides actionable insights. It drafts follow‑up emails, syncs notes to CRMs, and offers analytics to improve win rates. Targeted at sales and customer‑success teams, Convo integrates with Zoom, Google Meet, Microsoft Teams, and Webex, offering plans from $22.49/month.
image: https://www.itsconvo.com/logo_new.png
json_schemas:
- name: CalendarEvent
  property_count: 5
  slug: itsconvo-com-calendar-event
- name: ContactBriefing
  property_count: 6
  slug: itsconvo-com-contact-briefing
- name: FeedbackResponse
  property_count: 5
  slug: itsconvo-com-feedback-response
- name: KeypointsResponse
  property_count: 4
  slug: itsconvo-com-keypoints-response
- name: UnresolvedThread
  property_count: 9
  slug: itsconvo-com-unresolved-thread
- name: UserProfile
  property_count: 3
  slug: itsconvo-com-user-profile
jsonld:
- class_count: 18
  name: Itsconvo Com Context
  property_count: 61
  slug: itsconvo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.itsconvo.com requiring an API key.
  name: Convo MCP Server
  slug: itsconvo-com-mcp-yml
modified: '2026-11-12'
name: Convo
nav: Providers
network: true
overview: 'Convo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including AI Generation API, Calendar API, Contacts API, and 3 more. Tagged areas include Company, Artificial Intelligence, Sales, Coaching, and Real-Time.


  The Convo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Convo''s developer surface includes authentication, getting-started guide, API reference, documentation, engineering blog, pricing, support, and 26 more developer resources.'
plans:
- name: Convo Plans Pricing
  plan_count: 3
  slug: itsconvo-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Convo Rate Limits
  slug: itsconvo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Convo API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 5
  slug: itsconvo-com-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.39
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 74.6
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/itsconvo-com/itsconvo-com-2026-12-08T221429.png
security:
- kind: authentication
  name: Convo Authentication
  slug: itsconvo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Convo Domain Security
  slug: itsconvo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Convo Trust Center
  slug: itsconvo-com-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: itsconvo-com-ai-generation-workflow
  slug: itsconvo-com-ai-generation-workflow
  url: https://artifacts.apis.io/itsconvo-com/skills/itsconvo-com-ai-generation-workflow.md
- name: itsconvo-com-manage-webhooks
  slug: itsconvo-com-manage-webhooks
  url: https://artifacts.apis.io/itsconvo-com/skills/itsconvo-com-manage-webhooks.md
- name: itsconvo-com-share-conversation
  slug: itsconvo-com-share-conversation
  url: https://artifacts.apis.io/itsconvo-com/skills/itsconvo-com-share-conversation.md
slug: itsconvo-com
tags:
- Company
- Artificial Intelligence
- Sales
- Coaching
- Real-Time
website: https://www.itsconvo.com/
---

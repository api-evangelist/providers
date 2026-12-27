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
  - sandbox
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CallChatSyn Agentic Access
  operation_count: 4
  slug: callchatsyn-com-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://callchatsyn.com
  baseurl_source: declared
  description: The Answer API from CallChatSyn — 1 operation(s) for answer.
  name: CallChatSyn Answer API
  slug: callchatsyn-com-answer-api
- baseURL: https://callchatsyn.com
  baseurl_source: declared
  description: The Bookings API from CallChatSyn — 2 operation(s) for bookings.
  name: CallChatSyn Bookings API
  slug: callchatsyn-com-bookings-api
- baseURL: https://callchatsyn.com
  baseurl_source: declared
  description: The Slots API from CallChatSyn — 1 operation(s) for slots.
  name: CallChatSyn Slots API
  slug: callchatsyn-com-slots-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/callchatsyn-com/capabilities/callchatsyn-com-capability-edges.yml
  title: CallChatSyn Business Capability Map
  type: CapabilityMap
  url: capabilities/callchatsyn-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/callchatsyn-com/agentic-access/callchatsyn-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/callchatsyn-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/callchatsyn-com/rate-limits/callchatsyn-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callchatsyn-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callchatsyn-com/plans/callchatsyn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callchatsyn-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callchatsyn-com/rules/callchatsyn-com-rules.yml
  title: ''
  type: Spectral
  url: rules/callchatsyn-com-rules.yml
- group: design
  href: https://artifacts.apis.io/callchatsyn-com/json-ld/callchatsyn-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callchatsyn-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/callchatsyn-com/vocabulary/callchatsyn-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callchatsyn-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/callchatsyn-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/callchatsyn-com/data-model/callchatsyn-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callchatsyn-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/callchatsyn-com/sandbox/callchatsyn-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/callchatsyn-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/callchatsyn-com/lifecycle/callchatsyn-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callchatsyn-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callchatsyn-com/errors/callchatsyn-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callchatsyn-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/callchatsyn-com/conformance/callchatsyn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callchatsyn-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/callchatsyn-com/overlays/callchatsyn-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/callchatsyn-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/callchatsyn-com/mcp/callchatsyn-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/callchatsyn-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/callchatsyn-com/mcp/callchatsyn-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callchatsyn-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/callchatsyn-com/hosts/callchatsyn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callchatsyn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/callchatsyn-com/vendors/callchatsyn-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callchatsyn-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/callchatsyn-com/packages/callchatsyn-com-packages.yml
  title: ''
  type: SDKs
  url: packages/callchatsyn-com-packages.yml
- group: build
  href: https://artifacts.apis.io/callchatsyn-com/packages/callchatsyn-com-packages.yml
  title: ''
  type: Packages
  url: packages/callchatsyn-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://callchatsyn.com/setup
- group: auth
  href: https://artifacts.apis.io/callchatsyn-com/authentication/callchatsyn-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callchatsyn-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://callchatsyn.com/
- group: auth
  href: https://artifacts.apis.io/callchatsyn-com/security/callchatsyn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callchatsyn-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://callchatsyn.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://callchatsyn.com/developers/whatsapp
- group: start
  title: ''
  type: SignUp
  url: https://callchatsyn.com/signup
- group: start
  title: ''
  type: Login
  url: https://callchatsyn.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callchatsyn.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callchatsyn.com/privacy
- group: commercial
  href: https://artifacts.apis.io/callchatsyn-com/terms/callchatsyn-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callchatsyn-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callchatsyn-com/privacy/callchatsyn-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callchatsyn-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callchatsyn-com/eligibility/callchatsyn-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callchatsyn-com-eligibility.yml
created: '2026-11-03'
description: CallChatSyn is an AI receptionist and 24/7 answering service for small businesses. A pre-trained voice and messaging agent answers business calls, WhatsApp and website chat day and night, handles common questions and books appointments, with flat monthly pricing in Singapore dollars (S$69/mo for up to 80 calls; website chat only from S$39/mo). The CallChatSyn API exposes a business's answering bot, order status and booking calendar to its own website, app or AI agent, described by a public OpenAPI document and an MCP endpoint.
finops:
- has_sources: true
  method: derived
  name: CallChatSyn Finops
  primary_unit: subscription
  service_category: ''
  slug: callchatsyn-com-finops
  template: false
image: https://callchatsyn.com/og-image.png
jsonld:
- class_count: 1
  name: Callchatsyn Com Context
  property_count: 1
  slug: callchatsyn-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at callchatsyn.com requiring an API key; 4 tools listed.
  name: CallChatSyn MCP Server
  slug: callchatsyn
modified: '2026-11-03'
name: CallChatSyn
nav: Providers
network: true
overview: 'CallChatSyn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Answer API, Bookings API, and Slots API. Tagged areas include Company, AI Receptionist, Answering Service, Voice AI, and Appointment Booking.


  The CallChatSyn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CallChatSyn''s developer surface includes sandbox, getting-started guide, authentication, documentation, signup flow, and 28 more developer resources.'
plans:
- name: CallChatSyn Plans Pricing
  plan_count: 4
  slug: callchatsyn-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: CallChatSyn Rate Limits
  slug: callchatsyn-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: CallChatSyn API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: callchatsyn-com-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.2
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 55.5
    developer_ergonomics: 57.6
    discoverability: 68.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/callchatsyn-com/callchatsyn-com-2026-12-08T195218.png
security:
- kind: authentication
  name: CallChatSyn Authentication
  slug: callchatsyn-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: CallChatSyn Domain Security
  slug: callchatsyn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: answer-and-book-a-customer
  slug: callchatsyn-com-answer-and-book-a-customer
  url: https://artifacts.apis.io/callchatsyn-com/skills/callchatsyn-com-answer-and-book-a-customer.md
slug: callchatsyn-com
tags:
- Company
- AI Receptionist
- Answering Service
- Voice AI
- Appointment Booking
- Chatbots
- WhatsApp
- Small Business
- MCP
website: https://callchatsyn.com/
---

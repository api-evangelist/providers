---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Harmony Agentic Access
  operation_count: 9
  slug: harmony-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.harmony.io/service-desk
  baseurl_source: declared
  description: The tickets API from Harmony — 6 operation(s) for tickets.
  name: Harmony Tickets API
  phrasing_intents:
  - id: createTicket
    intent: Create a support ticket
    question: How do I open a new support ticket for a user?
  - id: listTickets
    intent: List support tickets
    question: How do I list all tickets of a certain priority?
  - id: getTicketByID
    intent: Get a support ticket
    question: How do I see the full details of one ticket?
  - id: updateTicket
    intent: Update a support ticket
    question: How do I change the priority or assignee of an existing ticket?
  - id: queryTickets
    intent: Query tickets with complex filters
    question: How do I find tickets that match several metadata filters at once?
  - id: bulkUpdateTickets
    intent: Update many tickets at once
    question: How do I reassign a batch of tickets in one call?
  - id: getTicketCustomFields
    intent: Get a ticket's custom field values
    question: What custom field values are set on a ticket?
  - id: setTicketCustomFields
    intent: Set a ticket's custom field values
    question: How do I fill in custom fields on a ticket?
  phrasing_ops: 9
  slug: harmony-tickets-api
arazzos:
- description: Create a service-desk ticket, read it back, triage it, and audit the change.
  name: Harmony — create and triage an IT ticket
  slug: harmony-create-and-triage-ticket
artifact_total: 12
collections:
- collection_type: open
  name: service-desk tickets API
  slug: open-harmony-tickets-api
common:
- group: commercial
  href: https://artifacts.apis.io/harmony/plans/harmony-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harmony-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/harmony/rate-limits/harmony-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harmony-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://harmony.io/feed.xml
- group: other
  href: https://artifacts.apis.io/harmony/capabilities/harmony-capability-edges.yml
  title: Harmony Business Capability Map
  type: CapabilityMap
  url: capabilities/harmony-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.harmony.io/
- group: agent
  href: https://artifacts.apis.io/harmony/mcp/harmony-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/harmony-mcp.yml
- group: other
  href: https://artifacts.apis.io/harmony/overlays/harmony-service-desk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/harmony-service-desk-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/harmony/security/harmony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harmony-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.harmony.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.harmony.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.harmony.io/api-references/api-documentation/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.harmony.io/getting-started/welcome
- group: operate
  title: ''
  type: Support
  url: mailto:support@harmony.io
- group: company
  title: ''
  type: Blog
  url: https://harmony.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harmonyso
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harmony.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harmony.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.harmony.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.harmony.io/
- group: agent
  href: https://artifacts.apis.io/harmony/llms/harmony-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harmony-llms.txt
- group: design
  href: https://artifacts.apis.io/harmony/lifecycle/harmony-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harmony-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/harmony/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/harmony/arazzo/harmony-create-and-triage-ticket.yml
  title: Create and triage an IT ticket
  type: Arazzo
  url: arazzo/harmony-create-and-triage-ticket.yml
- group: agent
  href: https://artifacts.apis.io/harmony/agentic-access/harmony-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harmony-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/harmony/authentication/harmony-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harmony-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/harmony/terms/harmony-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harmony-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harmony/privacy/harmony-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harmony-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harmony/compliance/harmony-compliance.yml
  title: ''
  type: Attestations
  url: compliance/harmony-compliance.yml
- group: other
  href: https://artifacts.apis.io/harmony/eligibility/harmony-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harmony-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harmony/ai-preferences/harmony-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harmony-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harmony/data-license/harmony-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harmony-data-license.yml
created: '2026-07-17'
description: Harmony is an agentic enterprise service management (ESM) platform that gives every employee an always-on AI expert for IT, HR, finance, procurement, and legal service requests inside Slack and Microsoft Teams. Its AI agents autonomously resolve requests — password and MFA resets, application access, device recovery, employee onboarding and offboarding — using a context graph that connects each employee's identity, devices, applications, and history, often resolving issues before a ticket is opened. Harmony exposes a public REST Service Desk API for programmatically listing, creating, updating, querying, and bulk-updating tickets along with their custom fields and activity history. Founded in 2025 by Nitzan Shapira and Ran Ribenzaft and backed by Lightspeed Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Harmony Finops
  primary_unit: ''
  service_category: ''
  slug: harmony-finops
  template: true
image: https://harmony.io/favicon.ico
layout: provider
modified: '2026-10-06'
name: Harmony
nav: Providers
network: true
overview: 'Harmony publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tickets API. Tagged areas include ITSM, Service Desk, Ticketing, Enterprise Service Management, and AI Agents.


  The Harmony catalog on APIs.io includes 1 Spectral governance ruleset.


  Harmony''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 25 more developer resources.'
plans:
- name: Harmony Plans Pricing
  plan_count: 1
  slug: harmony-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Harmony Rate Limits
  slug: harmony-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Harmony API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: harmony-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.04
  coverage:
    artifact_dirs: 38
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/harmony/harmony-2026-07-25T220731.png
security:
- kind: authentication
  name: Harmony Authentication
  slug: harmony-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Harmony Domain Security
  slug: harmony-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create and triage an IT ticket
  slug: harmony-create-and-triage-ticket
  url: https://artifacts.apis.io/harmony/skills/harmony-create-and-triage-ticket.md
- name: Query and bulk-update tickets
  slug: harmony-query-and-bulk-update-tickets
  url: https://artifacts.apis.io/harmony/skills/harmony-query-and-bulk-update-tickets.md
slug: harmony
tags:
- ITSM
- Service Desk
- Ticketing
- Enterprise Service Management
- AI Agents
- IT Automation
- Help Desk
- Identity
- Company
website: https://www.harmony.io/
---

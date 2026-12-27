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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: SuperMailOS Agentic Access
  operation_count: 32
  slug: supermailos-com-agentic-access
  summary_line: 32 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://supermailos.com
  baseurl_source: declared
  description: The Agent inboxes API from SuperMailOS — 7 operation(s) for agent inboxes.
  name: SuperMailOS Agent inboxes API
  slug: supermailos-com-agent-inboxes-api
- baseURL: https://supermailos.com
  baseurl_source: declared
  description: The Approvals API from SuperMailOS — 4 operation(s) for approvals.
  name: SuperMailOS Approvals API
  slug: supermailos-com-approvals-api
- baseURL: https://supermailos.com
  baseurl_source: declared
  description: The Attachments API from SuperMailOS — 1 operation(s) for attachments.
  name: SuperMailOS Attachments API
  slug: supermailos-com-attachments-api
- baseURL: https://supermailos.com
  baseurl_source: declared
  description: The Domains API from SuperMailOS — 4 operation(s) for domains.
  name: SuperMailOS Domains API
  slug: supermailos-com-domains-api
- baseURL: https://supermailos.com
  baseurl_source: declared
  description: The Mailboxes API from SuperMailOS — 1 operation(s) for mailboxes.
  name: SuperMailOS Mailboxes API
  slug: supermailos-com-mailboxes-api
- baseURL: https://supermailos.com
  baseurl_source: declared
  description: The Messages API from SuperMailOS — 3 operation(s) for messages.
  name: SuperMailOS Messages API
  slug: supermailos-com-messages-api
- baseURL: https://supermailos.com
  baseurl_source: declared
  description: The Sending API from SuperMailOS — 3 operation(s) for sending.
  name: SuperMailOS Sending API
  slug: supermailos-com-sending-api
- baseURL: https://supermailos.com
  baseurl_source: declared
  description: The Threads API from SuperMailOS — 3 operation(s) for threads.
  name: SuperMailOS Threads API
  slug: supermailos-com-threads-api
artifact_total: 25
asyncapis:
- description: ''
  name: Supermailos Com Webhooks
  slug: supermailos-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/supermailos-com/capabilities/supermailos-com-capability-edges.yml
  title: SuperMailOS Business Capability Map
  type: CapabilityMap
  url: capabilities/supermailos-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/supermailos-com/agentic-access/supermailos-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/supermailos-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/supermailos-com/plans/supermailos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supermailos-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/supermailos-com/rules/supermailos-com-rules.yml
  title: ''
  type: Spectral
  url: rules/supermailos-com-rules.yml
- group: design
  href: https://artifacts.apis.io/supermailos-com/json-ld/supermailos-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supermailos-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/supermailos-com/vocabulary/supermailos-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supermailos-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/supermailos-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/supermailos-com/asyncapi/supermailos-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/supermailos-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/supermailos-com/data-model/supermailos-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supermailos-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/supermailos-com/conventions/supermailos-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/supermailos-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/supermailos-com/conventions/supermailos-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supermailos-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/supermailos-com/errors/supermailos-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supermailos-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/supermailos-com/conformance/supermailos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supermailos-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supermailos-com/llms/supermailos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supermailos-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/supermailos-com/well-known/supermailos-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supermailos-com-security.txt
- group: agent
  href: https://artifacts.apis.io/supermailos-com/well-known/supermailos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supermailos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/supermailos-com/hosts/supermailos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supermailos-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://supermailos.com/status
- group: auth
  title: ''
  type: Security
  url: https://supermailos.com/features/security
- group: start
  title: ''
  type: Login
  url: https://supermailos.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://supermailos.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://supermailos.com/docs/dns-setup
- group: auth
  href: https://artifacts.apis.io/supermailos-com/authentication/supermailos-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supermailos-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/supermailos-com/security/supermailos-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supermailos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supermailos-com/security/supermailos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supermailos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supermailos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://supermailos.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://supermailos.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://supermailos.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supermailos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supermailos.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://supermailos.com/contact
created: '2026-11-26'
description: SuperMailOS provides a unified email inbox for users who own multiple domains, allowing each domain to have its own mailbox and unlimited aliases. It offers business‑grade email with IMAP/SMTP support, native mobile apps, AI‑agent mailboxes, and a pricing model starting at $3 per mailbox. The service integrates with popular DNS providers and includes tools like an email‑cost calculator and domain‑management features.
image: https://supermailos.com/og?v=1f8en4p
json_schemas:
- name: AgentApproval
  property_count: 18
  slug: supermailos-com-agent-approval
- name: AgentInbox
  property_count: 19
  slug: supermailos-com-agent-inbox
- name: DomainSummary
  property_count: 10
  slug: supermailos-com-domain-summary
- name: Message
  property_count: 19
  slug: supermailos-com-message
- name: ReplyRequest
  property_count: 10
  slug: supermailos-com-reply-request
- name: Thread
  property_count: 16
  slug: supermailos-com-thread
jsonld:
- class_count: 34
  name: Supermailos Com Context
  property_count: 132
  slug: supermailos-com-context
layout: provider
modified: '2026-11-26'
name: SuperMailOS
nav: Providers
network: true
overview: 'SuperMailOS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent inboxes API, Approvals API, Attachments API, and 5 more. Tagged areas include Email, Software-as-a-Service, Business, Domains, and Productivity.


  The SuperMailOS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SuperMailOS''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, pricing, support, and 25 more developer resources.'
plans:
- name: SuperMailOS Plans Pricing
  plan_count: 2
  slug: supermailos-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: SuperMailOS API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 5
  slug: supermailos-com-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.34
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 45.2
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: SuperMailOS Authentication
  slug: supermailos-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SuperMailOS Domain Security
  slug: supermailos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SuperMailOS Vulnerability Disclosure
  slug: supermailos-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: supermailos-com-approvals-process
  slug: supermailos-com-approvals-process
  url: https://artifacts.apis.io/supermailos-com/skills/supermailos-com-approvals-process.md
- name: supermailos-com-create-inbox-with-key
  slug: supermailos-com-create-inbox-with-key
  url: https://artifacts.apis.io/supermailos-com/skills/supermailos-com-create-inbox-with-key.md
- name: supermailos-com-manage-domains
  slug: supermailos-com-manage-domains
  url: https://artifacts.apis.io/supermailos-com/skills/supermailos-com-manage-domains.md
slug: supermailos-com
tags:
- Email
- Software-as-a-Service
- Business
- Domains
- Productivity
website: https://supermailos.com/
---

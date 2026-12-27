---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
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
    pagination_ratio: paginated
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
  score: 65.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: SAGARIS Agentic Access
  operation_count: 21
  slug: sagaris-agentic-access
  summary_line: 21 operations · 11 acting
api_count: 1
apis:
- description: MCP server over Streamable HTTP (stateless JSON mode), workspace-key bearer auth. CRM reads only; the few write tools are approval-bound and need their own scopes -- Social checklist tools submit draf
  name: SAGARIS MCP Server
  slug: sagaris-mcp-server
- baseURL: https://www.sagaris.ai/api/v1
  baseurl_source: declared
  description: Log manual activities on a contact.
  name: SAGARIS Activities API
  slug: sagaris-activities-api
- baseURL: https://www.sagaris.ai/api/v1
  baseurl_source: declared
  description: Read calls, including those the AI receptionist answered, with transcripts.
  name: SAGARIS Calls API
  slug: sagaris-calls-api
- baseURL: https://www.sagaris.ai/api/v1
  baseurl_source: declared
  description: Create, update, tag, and list contacts.
  name: SAGARIS Contacts API
  slug: sagaris-contacts-api
- baseURL: https://www.sagaris.ai/api/v1
  baseurl_source: declared
  description: Create opportunities for workspace contacts.
  name: SAGARIS Deals API
  slug: sagaris-deals-api
- baseURL: https://www.sagaris.ai/api/v1
  baseurl_source: declared
  description: List sequences and enroll contacts.
  name: SAGARIS Sequences API
  slug: sagaris-sequences-api
- baseURL: https://www.sagaris.ai/api/v1
  baseurl_source: declared
  description: Read the Social checklist and what is due, and hand an item's output to a person for approval. Nothing here publishes or sends.
  name: SAGARIS Social checklist API
  slug: sagaris-social-checklist-api
- baseURL: https://www.sagaris.ai/api/v1
  baseurl_source: declared
  description: Add emails to the workspace suppression list.
  name: SAGARIS Suppression API
  slug: sagaris-suppression-api
- baseURL: https://www.sagaris.ai/api/v1
  baseurl_source: declared
  description: The Linked In API from SAGARIS — 1 operation(s) for linked in.
  name: SAGARIS Linked In API
  slug: sagaris-linked-in-api
artifact_total: 34
asyncapis:
- description: ''
  name: Sagaris Webhooks
  slug: sagaris-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sagaris/capabilities/sagaris-capability-edges.yml
  title: SAGARIS Business Capability Map
  type: CapabilityMap
  url: capabilities/sagaris-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sagaris/agentic-access/sagaris-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sagaris-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sagaris/rate-limits/sagaris-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sagaris-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sagaris/plans/sagaris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sagaris-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sagaris/rules/sagaris-rules.yml
  title: ''
  type: Spectral
  url: rules/sagaris-rules.yml
- group: design
  href: https://artifacts.apis.io/sagaris/json-ld/sagaris-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sagaris-context.jsonld
- group: design
  href: https://artifacts.apis.io/sagaris/vocabulary/sagaris-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sagaris-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sagaris/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sagaris/asyncapi/sagaris-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sagaris-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sagaris/data-model/sagaris-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sagaris-data-model.yml
- group: design
  href: https://artifacts.apis.io/sagaris/conventions/sagaris-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sagaris-conventions.yml
- group: design
  href: https://artifacts.apis.io/sagaris/conventions/sagaris-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sagaris-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.sagaris.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://www.sagaris.ai/trust
- group: auth
  href: https://artifacts.apis.io/sagaris/authentication/sagaris-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sagaris-authentication.yml
- group: design
  href: https://artifacts.apis.io/sagaris/errors/sagaris-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sagaris-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sagaris/conformance/sagaris-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sagaris-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sagaris/well-known/sagaris-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sagaris-security.txt
- group: auth
  href: https://artifacts.apis.io/sagaris/well-known/sagaris-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sagaris-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sagaris/well-known/sagaris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sagaris-well-known.yml
- group: other
  href: https://artifacts.apis.io/sagaris/hosts/sagaris-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sagaris-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.sagaris.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sagaris.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/sagaris/security/sagaris-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sagaris-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sagaris/security/sagaris-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sagaris-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sagaris/security/sagaris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sagaris-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sagaris.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sagaris.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sagaris.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sagaris.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.sagaris.ai/contact
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sagaris.ai/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/sagaris/llms/sagaris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sagaris-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.sagaris.ai/
- group: other
  title: ''
  type: APIsJSON
  url: https://www.sagaris.ai/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://www.sagaris.ai/docs
- group: agent
  title: ''
  type: MCPServer
  url: https://www.sagaris.ai/mcp
created: '2026-08-24'
description: 'SAGARIS is an agentic revenue operating system for B2B sales teams — CRM, dialer, inbox, SMS, an AI receptionist and an AI coach in one system, where AI agents act on the pipeline under approval gates and an audit trail rather than only reporting on it. Pricing is public per founding seat per month, with a custom Enterprise plan. SAGARIS serves a Model Context Protocol endpoint authenticated with a workspace API key: CRM access is read-only, and a few scoped write tools submit Social checklist drafts for a person to approve or coordinate approval-gated LinkedIn actions, each behind its own API key scope. Social publishing itself is not live yet.'
image: https://www.sagaris.ai/img/og/sagaris-card-v2-1200x630.jpg
json_schemas:
- name: Activity
  property_count: 8
  slug: sagaris-activity
- name: CallDetail
  property_count: 18
  slug: sagaris-call-detail
- name: Call
  property_count: 17
  slug: sagaris-call
- name: Contact
  property_count: 14
  slug: sagaris-contact
- name: Deal
  property_count: 10
  slug: sagaris-deal
- name: ListMeta
  property_count: 4
  slug: sagaris-list-meta
- name: SequenceEnrollment
  property_count: 7
  slug: sagaris-sequence-enrollment
- name: Sequence
  property_count: 6
  slug: sagaris-sequence
- name: SocialChecklistItemContext
  property_count: 5
  slug: sagaris-social-checklist-item-context
- name: SocialChecklistItem
  property_count: 22
  slug: sagaris-social-checklist-item
- name: SocialChecklistListMeta
  property_count: 8
  slug: sagaris-social-checklist-list-meta
- name: Suppression
  property_count: 6
  slug: sagaris-suppression
jsonld:
- class_count: 16
  name: Sagaris Context
  property_count: 88
  slug: sagaris-context
layout: provider
mcp_servers:
- description: ''
  name: SAGARIS MCP Server
  slug: mcp
- description: ''
  name: SAGARIS MCP Server
  slug: mcp-2
modified: '2026-12-03'
name: SAGARIS
nav: Providers
network: true
overview: 'SAGARIS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activities API, Calls API, Contacts API, and 6 more. Tagged areas include CRM, Sales, Revenue Operations, MCP, and AI Agents.


  The SAGARIS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SAGARIS''s developer surface includes authentication, getting-started guide, engineering blog, pricing, documentation, and 32 more developer resources.'
plans:
- name: SAGARIS Plans Pricing
  plan_count: 2
  slug: sagaris-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: SAGARIS Rate Limits
  slug: sagaris-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: SAGARIS API Rules
  rule_count: 73
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 8
  slug: sagaris-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.43
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 80.1
    developer_ergonomics: 41.2
    discoverability: 91.7
    operational_transparency: 45.2
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sagaris/sagaris-2026-09-02T154255.png
security:
- kind: authentication
  name: SAGARIS Authentication
  slug: sagaris-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SAGARIS Domain Security
  slug: sagaris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAGARIS Vulnerability Disclosure
  slug: sagaris-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SAGARIS Trust Center
  slug: sagaris-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
skill_count: 1
skills:
- name: contact
  slug: sagaris-contact
  url: https://artifacts.apis.io/sagaris/skills/sagaris-contact.md
slug: sagaris
tags:
- CRM
- Sales
- Revenue Operations
- MCP
- AI Agents
website: https://www.sagaris.ai/
---

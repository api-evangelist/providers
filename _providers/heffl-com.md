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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Heffl Agentic Access
  operation_count: 33
  slug: heffl-com-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.heffl.com/api/v1
  baseurl_source: declared
  description: The Clients API from Heffl — 2 operation(s) for clients.
  name: Heffl Clients API
  slug: heffl-com-clients-api
- baseURL: https://api.heffl.com/api/v1
  baseurl_source: declared
  description: The Deals API from Heffl — 2 operation(s) for deals.
  name: Heffl Deals API
  slug: heffl-com-deals-api
- baseURL: https://api.heffl.com/api/v1
  baseurl_source: declared
  description: The Invoices API from Heffl — 1 operation(s) for invoices.
  name: Heffl Invoices API
  slug: heffl-com-invoices-api
- baseURL: https://api.heffl.com/api/v1
  baseurl_source: declared
  description: The Leads API from Heffl — 2 operation(s) for leads.
  name: Heffl Leads API
  slug: heffl-com-leads-api
- baseURL: https://api.heffl.com/api/v1
  baseurl_source: declared
  description: The Reference Data API from Heffl — 7 operation(s) for reference data.
  name: Heffl Reference Data API
  slug: heffl-com-reference-data-api
- baseURL: https://api.heffl.com/api/v1
  baseurl_source: declared
  description: The Tasks API from Heffl — 2 operation(s) for tasks.
  name: Heffl Tasks API
  slug: heffl-com-tasks-api
- baseURL: https://api.heffl.com/api/v1
  baseurl_source: declared
  description: The Users API from Heffl — 1 operation(s) for users.
  name: Heffl Users API
  slug: heffl-com-users-api
- baseURL: https://api.heffl.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Heffl — 2 operation(s) for webhooks.
  name: Heffl Webhooks API
  slug: heffl-com-webhooks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/heffl-com/capabilities/heffl-com-capability-edges.yml
  title: Heffl Business Capability Map
  type: CapabilityMap
  url: capabilities/heffl-com-capability-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heffl.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.heffl.com/getting-started/untitled-page
- group: docs
  title: ''
  type: Documentation
  url: https://docs.heffl.com/
- group: agent
  href: https://artifacts.apis.io/heffl-com/agentic-access/heffl-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heffl-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/heffl-com/plans/heffl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heffl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heffl-com/rules/heffl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/heffl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/heffl-com/vocabulary/heffl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heffl-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heffl-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heffl-com/conventions/heffl-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heffl-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/heffl-com/authentication/heffl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heffl-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/heffl-com/conformance/heffl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heffl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heffl-com/llms/heffl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heffl-com-llms.txt
- group: other
  href: https://artifacts.apis.io/heffl-com/a2a/heffl-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/heffl-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/heffl-com/well-known/heffl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heffl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/heffl-com/hosts/heffl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heffl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heffl-com/vendors/heffl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heffl-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://heffl.com/changelog
- group: start
  title: ''
  type: SignUp
  url: http://app.heffl.com/signup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.heffl.com\
- group: auth
  href: https://artifacts.apis.io/heffl-com/security/heffl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heffl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heffl.com/
- group: docs
  title: ''
  type: APIReference
  url: https://heffl.com/api-docs
- group: operate
  title: ''
  type: Support
  url: https://heffl.com/support
- group: company
  title: ''
  type: Blog
  url: https://heffl.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://heffl.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heffl.com/terms
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://heffl.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.heffl.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.heffl.com/.well-known/skills/index.json
created: '2026-11-11'
description: Heffl is an AI‑first CRM that works from your inbox, keeping conversations and deals together, briefing you before meetings, and drafting follow‑ups for approval. It integrates with ChatGPT and Claude, offering a smart inbox for small businesses. The platform automates lead capture, email tracking, and pipeline management, providing real‑time insights and AI‑generated suggestions to improve sales efficiency. Users can customize workflows, set reminders, and collaborate with team members, all within a secure, cloud‑based environment. Heffl aims to replace traditional CRMs by delivering a conversational, context‑aware experience that streamlines customer relationship management for small teams.
image: https://heffl.com/og/og-image.jpg
layout: provider
modified: '2026-11-11'
name: Heffl
nav: Providers
network: true
overview: 'Heffl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Clients API, Deals API, Invoices API, and 5 more. Tagged areas include CRM, Artificial Intelligence, Small Business, Inbox, and Automation.


  The Heffl catalog on APIs.io includes 1 Spectral governance ruleset.


  Heffl''s developer surface includes getting-started guide, documentation, authentication, changelog, signup flow, API reference, support, and 23 more developer resources.'
plans:
- name: Heffl Plans Pricing
  plan_count: 2
  slug: heffl-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Heffl API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: heffl-com-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.69
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heffl-com/heffl-com-2026-12-08T214154.png
security:
- kind: authentication
  name: Heffl Authentication
  slug: heffl-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Heffl Domain Security
  slug: heffl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: heffl-com-create-and-retrieve-lead
  slug: heffl-com-create-and-retrieve-lead
  url: https://artifacts.apis.io/heffl-com/skills/heffl-com-create-and-retrieve-lead.md
- name: heffl-com-create-client
  slug: heffl-com-create-client
  url: https://artifacts.apis.io/heffl-com/skills/heffl-com-create-client.md
- name: heffl-com-create-deal
  slug: heffl-com-create-deal
  url: https://artifacts.apis.io/heffl-com/skills/heffl-com-create-deal.md
- name: heffl-com-create-task
  slug: heffl-com-create-task
  url: https://artifacts.apis.io/heffl-com/skills/heffl-com-create-task.md
- name: heffl-com-manage-webhooks
  slug: heffl-com-manage-webhooks
  url: https://artifacts.apis.io/heffl-com/skills/heffl-com-manage-webhooks.md
slug: heffl-com
tags:
- CRM
- Artificial Intelligence
- Small Business
- Inbox
- Automation
website: https://heffl.com/
---

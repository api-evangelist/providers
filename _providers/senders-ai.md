---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Senders.ai Agentic Access
  operation_count: 29
  slug: senders-ai-agentic-access
  summary_line: 29 operations · 14 acting
api_count: 1
apis:
- baseURL: https://mcp.senders.ai/api/v1
  baseurl_source: declared
  description: The Campaigns API from Senders.ai — 3 operation(s) for campaigns.
  name: Senders.ai Campaigns API
  slug: senders-ai-campaigns-api
- baseURL: https://mcp.senders.ai/api/v1
  baseurl_source: declared
  description: The Leads API from Senders.ai — 3 operation(s) for leads.
  name: Senders.ai Leads API
  slug: senders-ai-leads-api
- baseURL: https://mcp.senders.ai/api/v1
  baseurl_source: declared
  description: The Mailboxes API from Senders.ai — 1 operation(s) for mailboxes.
  name: Senders.ai Mailboxes API
  slug: senders-ai-mailboxes-api
- baseURL: https://mcp.senders.ai/api/v1
  baseurl_source: declared
  description: The Prospecting API from Senders.ai — 5 operation(s) for prospecting.
  name: Senders.ai Prospecting API
  slug: senders-ai-prospecting-api
- baseURL: https://mcp.senders.ai/api/v1
  baseurl_source: declared
  description: The Prospects API from Senders.ai — 2 operation(s) for prospects.
  name: Senders.ai Prospects API
  slug: senders-ai-prospects-api
- baseURL: https://mcp.senders.ai/api/v1
  baseurl_source: declared
  description: The Replies API from Senders.ai — 1 operation(s) for replies.
  name: Senders.ai Replies API
  slug: senders-ai-replies-api
- baseURL: https://mcp.senders.ai/api/v1
  baseurl_source: declared
  description: The Suppression API from Senders.ai — 4 operation(s) for suppression.
  name: Senders.ai Suppression API
  slug: senders-ai-suppression-api
- baseURL: https://mcp.senders.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from Senders.ai — 7 operation(s) for webhooks.
  name: Senders.ai Webhooks API
  slug: senders-ai-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Senders Ai Webhooks
  slug: senders-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/senders-ai/capabilities/senders-ai-capability-edges.yml
  title: Senders.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/senders-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/senders-ai/agentic-access/senders-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/senders-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/senders-ai/plans/senders-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/senders-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/senders-ai/rules/senders-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/senders-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/senders-ai/json-ld/senders-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/senders-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/senders-ai/vocabulary/senders-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/senders-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/senders-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/senders-ai/asyncapi/senders-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/senders-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/senders-ai/data-model/senders-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/senders-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/senders-ai/conventions/senders-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/senders-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/senders-ai/conventions/senders-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/senders-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/senders-ai/errors/senders-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/senders-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/senders-ai/conformance/senders-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/senders-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/senders-ai/llms/senders-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/senders-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/senders-ai/well-known/senders-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/senders-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/senders-ai/hosts/senders-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/senders-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/senders-ai/vendors/senders-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/senders-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://senders.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.senders.ai/
- group: auth
  title: ''
  type: Security
  url: https://senders.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://senders.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://senders.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://senders.ai/login
- group: auth
  href: https://artifacts.apis.io/senders-ai/authentication/senders-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/senders-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/senders-ai/security/senders-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senders-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://senders.ai/
created: '2026-11-24'
description: Senders.ai provides an AI-first go-to-market system that aggregates data from 80+ sources, offering unique signals and scalable sending capabilities. Their platform includes GTM engineering services to integrate data pipelines into customer stacks, with free and paid plans for various needs.
image: https://senders.ai/assets/site2/og-v2.png
json_schemas:
- name: Campaign
  property_count: 8
  slug: senders-ai-campaign
- name: Lead
  property_count: 20
  slug: senders-ai-lead
- name: Mailbox
  property_count: 19
  slug: senders-ai-mailbox
- name: Prospect
  property_count: 16
  slug: senders-ai-prospect
- name: SearchBody
  property_count: 42
  slug: senders-ai-search-body
- name: SearchPage
  property_count: 1
  slug: senders-ai-search-page
jsonld:
- class_count: 36
  name: Senders Ai Context
  property_count: 166
  slug: senders-ai-context
layout: provider
modified: '2026-11-24'
name: Senders.ai
nav: Providers
network: true
overview: 'Senders.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Campaigns API, Leads API, Mailboxes API, and 5 more. Tagged areas include Marketing, Artificial Intelligence, Data, Software-as-a-Service, and Go-To-Market.


  The Senders.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Senders.ai''s developer surface includes pricing, authentication, and 24 more developer resources.'
plans:
- name: Senders.ai Plans Pricing
  plan_count: 3
  slug: senders-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Senders.ai API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: senders-ai-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.38
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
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
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Senders.ai Authentication
  slug: senders-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Senders.ai Domain Security
  slug: senders-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: senders-ai-campaign-enroll
  slug: senders-ai-campaign-enroll
  url: https://artifacts.apis.io/senders-ai/skills/senders-ai-campaign-enroll.md
- name: senders-ai-create-list-and-add-leads
  slug: senders-ai-create-list-and-add-leads
  url: https://artifacts.apis.io/senders-ai/skills/senders-ai-create-list-and-add-leads.md
- name: senders-ai-manage-suppressions
  slug: senders-ai-manage-suppressions
  url: https://artifacts.apis.io/senders-ai/skills/senders-ai-manage-suppressions.md
- name: senders-ai-manage-webhook
  slug: senders-ai-manage-webhook
  url: https://artifacts.apis.io/senders-ai/skills/senders-ai-manage-webhook.md
slug: senders-ai
tags:
- Marketing
- Artificial Intelligence
- Data
- Software-as-a-Service
- Go-To-Market
website: https://senders.ai/
---

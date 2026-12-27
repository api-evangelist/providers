---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 0
  name: Selda Agentic Access
  operation_count: 98
  slug: selda-ai-agentic-access
  summary_line: 98 operations · 66 acting
api_count: 1
apis:
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: 'The structured knowledge a human put in: products, partners, references, company facts, and the things Selda must never say.'
  name: Selda Brain API
  slug: selda-ai-brain-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Campaigns and the message structure that governs what their messages are made of.
  name: Selda Campaigns API
  slug: selda-ai-campaigns-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The `channels` functions.
  name: Selda Channels API
  slug: selda-ai-channels-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The `chats` functions.
  name: Selda Chats API
  slug: selda-ai-chats-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Resolving a company and the people to reach in it.
  name: Selda Company API
  slug: selda-ai-company-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Data connectors registered on a workspace.
  name: Selda Connectors API
  slug: selda-ai-connectors-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Credit balance, usage and plan.
  name: Selda Credits API
  slug: selda-ai-credits-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The `deals` functions.
  name: Selda Deals API
  slug: selda-ai-deals-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The drafted message on one run lead. Editing a draft never sends it.
  name: Selda Drafts API
  slug: selda-ai-drafts-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The full pipeline from a brief. It stops at the company list and waits for a person.
  name: Selda Engine API
  slug: selda-ai-engine-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Reporting that something happened outside Selda.
  name: Selda Events API
  slug: selda-ai-events-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: 'The Sales Inbox: putting a message into a conversation, in either direction.'
  name: Selda Inbox API
  slug: selda-ai-inbox-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The prose that grounds every message.
  name: Selda Knowledge API
  slug: selda-ai-knowledge-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Companies and people in a workspace.
  name: Selda Leads API
  slug: selda-ai-leads-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: 'Prospect material: raw files in, a campaign and a company list out.'
  name: Selda Material API
  slug: selda-ai-material-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Messages in a workspace, and the drafting of new ones. Nothing here sends.
  name: Selda Messages API
  slug: selda-ai-messages-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The `offerRequests` functions.
  name: Selda Offer Requests API
  slug: selda-ai-offerrequests-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Workspaces. A workspace is created in the Selda app, by a person, never over the API.
  name: Selda Projects API
  slug: selda-ai-projects-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Answering an inbound message. Every one of these writes a draft a person still sends.
  name: Selda Replies API
  slug: selda-ai-replies-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: 'Campaign runs: their status, their companies, their drafts.'
  name: Selda Runs API
  slug: selda-ai-runs-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The `signals` functions.
  name: Selda Signals API
  slug: selda-ai-signals-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: The `social` functions.
  name: Selda Social API
  slug: selda-ai-social-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: Outbound webhook endpoints, registered per organisation.
  name: Selda Webhooks API
  slug: selda-ai-webhooks-api
- baseURL: https://api.selda.ai
  baseurl_source: declared
  description: 'The workspace''s own LinkedIn, read only: status and daily limits, network, conversations and the day''s list. Nothing here sends, connects or changes anything on LinkedIn.'
  name: Selda Linked In API
  slug: selda-ai-linked-in-api
artifact_total: 33
asyncapis:
- description: ''
  name: Selda Ai Webhooks
  slug: selda-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/selda-ai/capabilities/selda-ai-capability-edges.yml
  title: Selda Business Capability Map
  type: CapabilityMap
  url: capabilities/selda-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/selda-ai/agentic-access/selda-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/selda-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/selda-ai/plans/selda-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selda-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/selda-ai/rules/selda-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/selda-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/selda-ai/json-ld/selda-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/selda-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/selda-ai/vocabulary/selda-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selda-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/selda-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/selda-ai/asyncapi/selda-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/selda-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/selda-ai/data-model/selda-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/selda-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/selda-ai/conventions/selda-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/selda-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/selda-ai/conventions/selda-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/selda-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/selda-ai/authentication/selda-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/selda-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/selda-ai/errors/selda-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/selda-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/selda-ai/conformance/selda-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selda-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selda-ai/llms/selda-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selda-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/selda-ai/well-known/selda-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/selda-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/selda-ai/hosts/selda-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/selda-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/selda-ai/vendors/selda-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/selda-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://selda.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Selda-AI
- group: operate
  title: ''
  type: ChangeLog
  url: https://selda.ai/changelog
- group: auth
  href: https://artifacts.apis.io/selda-ai/security/selda-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selda-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selda.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://selda.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.selda.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://selda.ai/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://selda.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://selda.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://selda.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://selda.ai/terms
created: '2026-11-24'
description: Selda Oy provides an AI‑powered sales automation platform that helps businesses find new customers, generate leads, and manage outreach across multiple channels. It integrates with popular tools like Gmail, Outlook, LinkedIn, WhatsApp, HubSpot, and Pipedrive, offering a unified inbox for messages and replies. Users can create personalized campaigns, automate follow‑ups, and keep data within the EU. The service includes pricing plans for startups to enterprises and emphasizes data privacy and EU residency.
image: https://selda.ai/og/en/home/card-v2.png
jsonld:
- class_count: 1
  name: Selda Ai Context
  property_count: 2
  slug: selda-ai-context
layout: provider
modified: '2026-11-24'
name: Selda
nav: Providers
network: true
overview: 'Selda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Brain API, Campaigns API, Channels API, and 21 more. Tagged areas include Sales Automation, Artificial Intelligence, Lead Generation, Multi-Channel Outreach, and EU Data Residency.


  The Selda catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Selda''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Selda Plans Pricing
  plan_count: 4
  slug: selda-ai-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Selda API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: selda-ai-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.56
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.8
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Selda Authentication
  slug: selda-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Selda Domain Security
  slug: selda-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: selda-ai-create-campaign-with-leads
  slug: selda-ai-create-campaign-with-leads
  url: https://artifacts.apis.io/selda-ai/skills/selda-ai-create-campaign-with-leads.md
- name: selda-ai-webhook-lifecycle
  slug: selda-ai-webhook-lifecycle
  url: https://artifacts.apis.io/selda-ai/skills/selda-ai-webhook-lifecycle.md
slug: selda-ai
tags:
- Sales Automation
- Artificial Intelligence
- Lead Generation
- Multi-Channel Outreach
- EU Data Residency
website: https://selda.ai/
---

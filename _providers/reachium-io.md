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
    agent_skills: false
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
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 119
  human_in_the_loop: 1
  name: Reachium Agentic Access
  operation_count: 130
  slug: reachium-io-agentic-access
  summary_line: 130 operations · 119 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.reachium.io
  baseurl_source: declared
  description: Generic bridge to the full MCP tool catalog.
  name: Reachium Actions API
  slug: reachium-io-actions-api
- baseURL: https://app.reachium.io
  baseurl_source: declared
  description: Read campaigns and manage their leads.
  name: Reachium Campaigns API
  slug: reachium-io-campaigns-api
- baseURL: https://app.reachium.io
  baseurl_source: declared
  description: Read the LinkedIn inbox.
  name: Reachium Conversations API
  slug: reachium-io-conversations-api
- baseURL: https://app.reachium.io
  baseurl_source: declared
  description: Read and update lead profiles.
  name: Reachium Leads API
  slug: reachium-io-leads-api
- baseURL: https://app.reachium.io
  baseurl_source: declared
  description: Send a LinkedIn direct message to a lead, starting a conversation if none exists.
  name: Reachium Messages API
  slug: reachium-io-messages-api
- baseURL: https://app.reachium.io
  baseurl_source: declared
  description: About this API.
  name: Reachium Meta API
  slug: reachium-io-meta-api
- baseURL: https://app.reachium.io
  baseurl_source: declared
  description: Send LinkedIn replies.
  name: Reachium Replies API
  slug: reachium-io-replies-api
- baseURL: https://app.reachium.io
  baseurl_source: declared
  description: Manage outbound webhook subscriptions and inspect delivery history.
  name: Reachium Webhooks API
  slug: reachium-io-webhooks-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/reachium-io/capabilities/reachium-io-capability-edges.yml
  title: Reachium Business Capability Map
  type: CapabilityMap
  url: capabilities/reachium-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reachium-io/agentic-access/reachium-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reachium-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reachium-io/plans/reachium-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reachium-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reachium-io/rules/reachium-io-rules.yml
  title: ''
  type: Spectral
  url: rules/reachium-io-rules.yml
- group: design
  href: https://artifacts.apis.io/reachium-io/json-ld/reachium-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reachium-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/reachium-io/vocabulary/reachium-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reachium-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reachium-io/data-model/reachium-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reachium-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/reachium-io/conventions/reachium-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reachium-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/reachium-io/conventions/reachium-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reachium-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/reachium-io/errors/reachium-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reachium-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reachium-io/conformance/reachium-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reachium-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reachium-io/llms/reachium-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reachium-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/reachium-io/well-known/reachium-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reachium-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/reachium-io/hosts/reachium-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reachium-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/reachium-io/vendors/reachium-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reachium-io-vendors.yml
- group: start
  href: https://app.reachium.io/auth/signup
  title: ''
  type: SignUp
  url: https://app.reachium.io/auth/signup?utm_source=reachium.io&utm_medium=cta&utm_campaign=navbar_cta
- group: start
  title: ''
  type: GettingStarted
  url: https://www.reachium.io/learn/setup
- group: docs
  title: ''
  type: APIReference
  url: https://www.reachium.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/reachium-io/authentication/reachium-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reachium-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reachium-io/security/reachium-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reachium-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reachium.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.reachium.io/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reachium.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reachium.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reachium.io/privacy
created: '2026-11-22'
description: Reachium is a B2B SaaS platform that automates LinkedIn outreach and pipeline building. Founded in 2024, it offers a cloud API to run campaigns, manage leads, and book meetings without browser extensions. The service claims 20K+ meetings booked and 27M+ impressions, serving over 2,600 teams. It provides pricing plans, agency solutions, case studies, and a research hub, positioning itself as a comprehensive LinkedIn automation suite.
image: https://www.reachium.io/opengraph-image.png?opengraph-image.113xjq0no2yi2.png
json_schemas:
- name: CampaignListItem
  property_count: 6
  slug: reachium-io-campaign-list-item
- name: Conversation
  property_count: 12
  slug: reachium-io-conversation
- name: LeadProfile
  property_count: 14
  slug: reachium-io-lead-profile
- name: WebhookDelivery
  property_count: 13
  slug: reachium-io-webhook-delivery
- name: WebhookEndpoint
  property_count: 14
  slug: reachium-io-webhook-endpoint
- name: WebhookEndpointWithSecret
  property_count: 15
  slug: reachium-io-webhook-endpoint-with-secret
jsonld:
- class_count: 11
  name: Reachium Io Context
  property_count: 57
  slug: reachium-io-context
layout: provider
modified: '2026-11-22'
name: Reachium
nav: Providers
network: true
overview: 'Reachium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Actions API, Campaigns API, Conversations API, and 5 more. Tagged areas include B2B, Software-as-a-Service, LinkedIn, Automation, and Outreach.


  The Reachium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reachium''s developer surface includes signup flow, getting-started guide, API reference, authentication, documentation, pricing, and 19 more developer resources.'
plans:
- name: Reachium Plans Pricing
  plan_count: 5
  slug: reachium-io-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Reachium API Rules
  rule_count: 61
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 14
  slug: reachium-io-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.61
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Reachium Authentication
  slug: reachium-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reachium Domain Security
  slug: reachium-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reachium-io
tags:
- B2B
- Software-as-a-Service
- LinkedIn
- Automation
- Outreach
website: https://reachium.io/
---

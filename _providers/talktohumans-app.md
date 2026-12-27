---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: TalkToHumans Agentic Access
  operation_count: 46
  slug: talktohumans-app-agentic-access
  summary_line: 46 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Activity for organization reporting.
  name: TalkToHumans Activity API
  slug: talktohumans-app-activity-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Playbooks and feedback for AI agents, shared with the MCP.
  name: TalkToHumans Agents API
  slug: talktohumans-app-agents-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: LinkedIn posts and comments, and the people who engage with them.
  name: TalkToHumans Content API
  slug: talktohumans-app-content-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Custom fields for contacts and companies.
  name: TalkToHumans Custom fields API
  slug: talktohumans-app-custom-fields-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Profile enrichment for LinkedIn contacts and companies.
  name: TalkToHumans Enrich API
  slug: talktohumans-app-enrich-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Organization details for the current API key.
  name: TalkToHumans Organization API
  slug: talktohumans-app-organization-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Sequences of contacts and conversations.
  name: TalkToHumans Sequences API
  slug: talktohumans-app-sequences-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Tags for contacts and companies.
  name: TalkToHumans Tags API
  slug: talktohumans-app-tags-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Message and sequence templates.
  name: TalkToHumans Templates API
  slug: talktohumans-app-templates-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: Saved TalkToHumans views.
  name: TalkToHumans Views API
  slug: talktohumans-app-views-api
- baseURL: https://api.talktohumans.app
  baseurl_source: declared
  description: LinkedIn accounts, contacts, companies, and conversations.
  name: TalkToHumans Linked In API
  slug: talktohumans-app-linked-in-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/talktohumans-app/capabilities/talktohumans-app-capability-edges.yml
  title: TalkToHumans Business Capability Map
  type: CapabilityMap
  url: capabilities/talktohumans-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/talktohumans-app/agentic-access/talktohumans-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talktohumans-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/talktohumans-app/rate-limits/talktohumans-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/talktohumans-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/talktohumans-app/plans/talktohumans-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talktohumans-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/talktohumans-app/rules/talktohumans-app-rules.yml
  title: ''
  type: Spectral
  url: rules/talktohumans-app-rules.yml
- group: design
  href: https://artifacts.apis.io/talktohumans-app/json-ld/talktohumans-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/talktohumans-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/talktohumans-app/vocabulary/talktohumans-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/talktohumans-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/talktohumans-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/talktohumans-app/data-model/talktohumans-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talktohumans-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/talktohumans-app/errors/talktohumans-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talktohumans-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talktohumans-app/conformance/talktohumans-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talktohumans-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/talktohumans-app/llms/talktohumans-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talktohumans-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/talktohumans-app/well-known/talktohumans-app-talktohumans-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/talktohumans-app-talktohumans-security.txt
- group: auth
  href: https://artifacts.apis.io/talktohumans-app/well-known/talktohumans-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/talktohumans-app-security.txt
- group: agent
  href: https://artifacts.apis.io/talktohumans-app/well-known/talktohumans-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talktohumans-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/talktohumans-app/hosts/talktohumans-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talktohumans-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/talktohumans-app/vendors/talktohumans-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talktohumans-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.talktohumans.app/security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.talktohumans.app/docs/product/setup
- group: docs
  title: ''
  type: APIReference
  url: https://www.talktohumans.app/docs/product
- group: auth
  href: https://artifacts.apis.io/talktohumans-app/authentication/talktohumans-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talktohumans-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/talktohumans-app/security/talktohumans-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/talktohumans-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/talktohumans-app/security/talktohumans-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talktohumans-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talktohumans.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.talktohumans.app/docs
- group: company
  title: ''
  type: Blog
  url: https://www.talktohumans.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.talktohumans.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talktohumans.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talktohumans.app/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.talktohumans.app
created: '2026-11-26'
description: TalkToHumans provides a safe LinkedIn MCP server that enables AI agents like Claude and ChatGPT to access your LinkedIn inbox, network, leads, and content. It operates through your logged‑in browser session, ensuring no credentials are shared, and adds a human‑guard layer for each action. The platform offers tools for outreach, CRM integration, and automated follow‑ups while keeping LinkedIn account activity minimal and secure.
image: https://www.talktohumans.app/images/open_graph/opengraph.png
json_schemas:
- name: CreateMessageDraftRequest
  property_count: 10
  slug: talktohumans-app-create-message-draft-request
- name: CreateViewRequest
  property_count: 17
  slug: talktohumans-app-create-view-request
- name: EnrichProfileRequest
  property_count: 6
  slug: talktohumans-app-enrich-profile-request
- name: SearchPeopleRequest
  property_count: 15
  slug: talktohumans-app-search-people-request
- name: SearchPostsRequest
  property_count: 11
  slug: talktohumans-app-search-posts-request
- name: UpdateViewRequest
  property_count: 16
  slug: talktohumans-app-update-view-request
jsonld:
- class_count: 120
  name: Talktohumans App Context
  property_count: 256
  slug: talktohumans-app-context
layout: provider
modified: '2026-11-26'
name: TalkToHumans
nav: Providers
network: true
overview: 'TalkToHumans publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activity API, Agents API, Content API, and 8 more. Tagged areas include Company, Artificial Intelligence, LinkedIn, MCP, and Automation.


  The TalkToHumans catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TalkToHumans'' developer surface includes getting-started guide, API reference, authentication, documentation, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: TalkToHumans Plans Pricing
  plan_count: 3
  slug: talktohumans-app-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: TalkToHumans Rate Limits
  slug: talktohumans-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: TalkToHumans API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 11
  slug: talktohumans-app-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TalkToHumans Authentication
  slug: talktohumans-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TalkToHumans Domain Security
  slug: talktohumans-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: TalkToHumans Vulnerability Disclosure
  slug: talktohumans-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: talktohumans-app-enrich-contact
  slug: talktohumans-app-enrich-contact
  url: https://artifacts.apis.io/talktohumans-app/skills/talktohumans-app-enrich-contact.md
- name: talktohumans-app-manage-templates
  slug: talktohumans-app-manage-templates
  url: https://artifacts.apis.io/talktohumans-app/skills/talktohumans-app-manage-templates.md
- name: talktohumans-app-manage-views
  slug: talktohumans-app-manage-views
  url: https://artifacts.apis.io/talktohumans-app/skills/talktohumans-app-manage-views.md
slug: talktohumans-app
tags:
- Company
- Artificial Intelligence
- LinkedIn
- MCP
- Automation
website: https://talktohumans.app/
---

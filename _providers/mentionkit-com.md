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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Mentionkit Agentic Access
  operation_count: 5
  slug: mentionkit-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.mentionkit.com
  baseurl_source: declared
  description: Read tracked keywords.
  name: Mentionkit Keywords API
  slug: mentionkit-com-keywords-api
- baseURL: https://api.mentionkit.com
  baseurl_source: declared
  description: Read mention feed data and update mention review status.
  name: Mentionkit Mentions API
  slug: mentionkit-com-mentions-api
- baseURL: https://api.mentionkit.com
  baseurl_source: declared
  description: Read organization profile, limits, and usage.
  name: Mentionkit Organization API
  slug: mentionkit-com-organization-api
- baseURL: https://api.mentionkit.com
  baseurl_source: declared
  description: Read organization projects.
  name: Mentionkit Projects API
  slug: mentionkit-com-projects-api
artifact_total: 17
asyncapis:
- description: ''
  name: Mentionkit Com Webhooks
  slug: mentionkit-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mentionkit-com/capabilities/mentionkit-com-capability-edges.yml
  title: Mentionkit Business Capability Map
  type: CapabilityMap
  url: capabilities/mentionkit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mentionkit-com/agentic-access/mentionkit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mentionkit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mentionkit-com/plans/mentionkit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mentionkit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mentionkit-com/rules/mentionkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mentionkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mentionkit-com/json-ld/mentionkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mentionkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mentionkit-com/vocabulary/mentionkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mentionkit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mentionkit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mentionkit-com/asyncapi/mentionkit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mentionkit-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mentionkit-com/data-model/mentionkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mentionkit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mentionkit-com/errors/mentionkit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mentionkit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mentionkit-com/conformance/mentionkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mentionkit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mentionkit-com/llms/mentionkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentionkit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mentionkit-com/well-known/mentionkit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mentionkit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mentionkit-com/hosts/mentionkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mentionkit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentionkit-com/vendors/mentionkit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mentionkit-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://mentionkit.com/changelog
- group: auth
  href: https://artifacts.apis.io/mentionkit-com/authentication/mentionkit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mentionkit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mentionkit-com/security/mentionkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentionkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentionkit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mentionkit.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mentionkit.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://mentionkit.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentionkit.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentionkit.com/terms
- group: agent
  title: ''
  type: MCP
  url: https://mentionkit.com/mcp
created: '2026-11-18'
description: Mentionkit is a social listening platform that monitors brand mentions, keywords, and competitor activity across multiple channels. It offers AI‑filtered actionable insights, API access, webhooks, and team collaboration tools for businesses to track and engage with relevant conversations.
image: https://mentionkit.com/banner.jpg
json_schemas:
- name: KeywordListResponse
  property_count: 2
  slug: mentionkit-com-keyword-list-response
- name: MeResponse
  property_count: 3
  slug: mentionkit-com-me-response
- name: MentionListResponse
  property_count: 5
  slug: mentionkit-com-mention-list-response
- name: MentionStatusUpdateRequest
  property_count: 1
  slug: mentionkit-com-mention-status-update-request
- name: MentionStatusUpdateResponse
  property_count: 3
  slug: mentionkit-com-mention-status-update-response
- name: ProjectListResponse
  property_count: 2
  slug: mentionkit-com-project-list-response
jsonld:
- class_count: 9
  name: Mentionkit Com Context
  property_count: 38
  slug: mentionkit-com-context
layout: provider
modified: '2026-11-18'
name: Mentionkit
nav: Providers
network: true
overview: 'Mentionkit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Keywords API, Mentions API, Organization API, and 1 more. Tagged areas include Company, Social Listening, Brand Monitoring, Webhook, and Software-as-a-Service.


  The Mentionkit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mentionkit''s developer surface includes changelog, authentication, documentation, pricing, support, and 20 more developer resources.'
plans:
- name: Mentionkit Plans Pricing
  plan_count: 2
  slug: mentionkit-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Mentionkit API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: mentionkit-com-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.65
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mentionkit-com/mentionkit-com-2026-12-08T230742.png
security:
- kind: authentication
  name: Mentionkit Authentication
  slug: mentionkit-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mentionkit Domain Security
  slug: mentionkit-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mentionkit-com
tags:
- Company
- Social Listening
- Brand Monitoring
- Webhook
- Software-as-a-Service
website: https://mentionkit.com/
---

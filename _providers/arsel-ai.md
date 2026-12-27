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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Arsel Agentic Access
  operation_count: 21
  slug: arsel-ai-agentic-access
  summary_line: 21 operations · 14 acting
api_count: 21
apis:
- baseURL: https://api.arsel.ai/api
  baseurl_source: declared
  description: REST API for the Arsel AI email marketing platform. Manage sending domains, contact lists and subscribers (create, import, update, subscribe/unsubscribe, delete), campaigns and email templates, send a
  name: Arsel API
  slug: arsel-api
- description: Official remote MCP server (Streamable HTTP, OAuth 2.0) that lets AI assistants such as Claude, ChatGPT, Cursor, Codex and VS Code manage an Arsel account's domains, contact lists, subscribers, segmen
  name: Arsel MCP Server
  slug: arsel-mcp-server
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/arsel-ai/capabilities/arsel-ai-capability-edges.yml
  title: Arsel Business Capability Map
  type: CapabilityMap
  url: capabilities/arsel-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/arsel-ai/agentic-access/arsel-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arsel-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/arsel-ai/rate-limits/arsel-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arsel-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/arsel-ai/rules/arsel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/arsel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/arsel-ai/json-ld/arsel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arsel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/arsel-ai/vocabulary/arsel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arsel-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arsel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arsel-ai/data-model/arsel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arsel-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/arsel-ai/changelog/arsel-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arsel-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/arsel-ai/errors/arsel-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/arsel-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/arsel-ai/errors/arsel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arsel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arsel-ai/conformance/arsel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arsel-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/arsel-ai/authentication/arsel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arsel-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/arsel-ai/mcp/arsel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arsel-ai-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/arsel-ai/plans/arsel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arsel-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/arsel-ai/llms/arsel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arsel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/arsel-ai/well-known/arsel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arsel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/arsel-ai/hosts/arsel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arsel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/arsel-ai/vendors/arsel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arsel-ai-vendors.yml
- group: start
  href: https://arsel.ai/register
  title: ''
  type: SignUp
  url: https://arsel.ai/register?utm_source=apidocs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.arsel.ai/
- group: auth
  href: https://artifacts.apis.io/arsel-ai/security/arsel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arsel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arsel.ai/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arsel.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arsel.ai/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://arsel.ai/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://arsel.ai/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arsel.ai/en/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arsel.ai/en/legal/privacy-policy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://arsel.ai/.well-known/agent-skills/index.json
created: '2026-12-02'
description: Arsel AI provides an email marketing platform that leverages artificial intelligence to create, personalize, and optimize email campaigns directly from your website. The service offers AI‑generated copy, design templates, deliverability tools, and automation features such as list management, domain warming, and one‑click unsubscribe. Arsel aims to boost engagement and conversion rates for businesses by simplifying email creation and improving inbox placement, while also offering analytics and compliance tools.
image: https://arsel.ai/images/og-default.png
json_schemas:
- name: AccountInfoResponse
  property_count: 3
  slug: arsel-ai-account-info-response
- name: AddSuppressionsResponse
  property_count: 2
  slug: arsel-ai-add-suppressions-response
- name: ContactListPaginator
  property_count: 13
  slug: arsel-ai-contact-list-paginator
- name: Domain
  property_count: 15
  slug: arsel-ai-domain
- name: SubscriberPaginator
  property_count: 13
  slug: arsel-ai-subscriber-paginator
- name: TemplatePaginator
  property_count: 13
  slug: arsel-ai-template-paginator
jsonld:
- class_count: 32
  name: Arsel Ai Context
  property_count: 87
  slug: arsel-ai-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server operated by Evotik, the maker of Arsel.ai. Connects Claude, ChatGPT, Cursor, Codex and VS Code to an Arsel email marketing account over OAuth 2.0 to manage domains, contact '
  name: Arsel MCP Server
  slug: arsel-mcp-server
modified: '2026-12-06'
name: Arsel
nav: Providers
network: true
overview: 'Arsel publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Email Marketing, Artificial Intelligence, Automation, and Software-as-a-Service.


  The Arsel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arsel''s developer surface includes changelog, authentication, signup flow, documentation, API reference, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Arsel Plans Pricing
  plan_count: 1
  slug: arsel-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Arsel Rate Limits
  slug: arsel-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Arsel API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 6
  slug: arsel-ai-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.86
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 41.3
    discoverability: 90.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arsel-ai/arsel-ai-2026-12-08T192852.png
security:
- kind: authentication
  name: Arsel Authentication
  slug: arsel-ai-authentication
  summary_line: bearer · 1 scheme
- kind: domain-security
  name: Arsel Domain Security
  slug: arsel-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: arsel-send-first-campaign
  slug: arsel-ai-send-first-campaign
  url: https://artifacts.apis.io/arsel-ai/skills/arsel-ai-send-first-campaign.md
- name: arsel-transactional-send
  slug: arsel-ai-transactional-send
  url: https://artifacts.apis.io/arsel-ai/skills/arsel-ai-transactional-send.md
slug: arsel-ai
tags:
- Company
- Email Marketing
- Artificial Intelligence
- Automation
- Software-as-a-Service
website: https://arsel.ai/en
---

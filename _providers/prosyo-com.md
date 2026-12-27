---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Prosyo Agentic Access
  operation_count: 5
  slug: prosyo-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://prosyo.com/ai
  baseurl_source: declared
  description: The Content API from Prosyo — 1 operation(s) for content.
  name: Prosyo Content API
  slug: prosyo-com-content-api
- baseURL: https://prosyo.com/ai
  baseurl_source: declared
  description: The Health API from Prosyo — 1 operation(s) for health.
  name: Prosyo Health API
  slug: prosyo-com-health-api
- baseURL: https://prosyo.com/ai
  baseurl_source: declared
  description: The Overview API from Prosyo — 1 operation(s) for overview.
  name: Prosyo Overview API
  slug: prosyo-com-overview-api
- baseURL: https://prosyo.com/ai
  baseurl_source: declared
  description: The Page API from Prosyo — 1 operation(s) for page.
  name: Prosyo Page API
  slug: prosyo-com-page-api
- baseURL: https://prosyo.com/ai
  baseurl_source: declared
  description: The Search API from Prosyo — 1 operation(s) for search.
  name: Prosyo Search API
  slug: prosyo-com-search-api
artifact_total: 13
asyncapis:
- description: ''
  name: Prosyo Com Webhooks
  slug: prosyo-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/prosyo-com/vocabulary/prosyo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prosyo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prosyo-com/data-model/prosyo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prosyo-com-data-model.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prosyo.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prosyo.com/privacy/
- group: agent
  href: https://artifacts.apis.io/prosyo-com/agentic-access/prosyo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prosyo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/prosyo-com/plans/prosyo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prosyo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prosyo-com/rules/prosyo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prosyo-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/prosyo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prosyo-com/asyncapi/prosyo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prosyo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prosyo-com/conformance/prosyo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prosyo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prosyo-com/llms/prosyo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prosyo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/prosyo-com/a2a/prosyo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prosyo-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/prosyo-com/well-known/prosyo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prosyo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prosyo-com/hosts/prosyo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prosyo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prosyo-com/vendors/prosyo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prosyo-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://prosyo.com/integration/webhooks/
- group: operate
  title: ''
  type: StatusPage
  url: https://prosyo.com/status/
- group: auth
  href: https://artifacts.apis.io/prosyo-com/security/prosyo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosyo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prosyo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://prosyo.com/ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://prosyo.com/ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://prosyo.com/product/
- group: operate
  title: ''
  type: Support
  url: https://prosyo.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://prosyo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prosyo-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://prosyo.com/pricing/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/prosyo-com/workspace
created: '2026-11-22'
description: Prosyo provides AI‑powered LinkedIn and email outreach tools that integrate with ChatGPT and Claude. The platform helps users find prospects, personalize messages, manage replies, and run outbound campaigns directly from large language model interfaces. It targets sales and marketing teams seeking automated, intelligent prospecting and communication workflows, offering a free starter tier and scalable features for growing businesses.
image: https://prosyo.com/wp-content/uploads/2026/09/Prosyo-dark-mode-outreach-dashboard-showing-campaign-analytics-lead-activity-conversions-replies-and-performance-metrics-1.webp
json_schemas:
- name: ContentList
  property_count: 0
  slug: prosyo-com-content-list
- name: Page
  property_count: 0
  slug: prosyo-com-page
- name: SearchResults
  property_count: 0
  slug: prosyo-com-search-results
layout: provider
modified: '2026-11-22'
name: Prosyo
nav: Providers
network: true
overview: 'Prosyo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Content API, Health API, Overview API, and 2 more. Tagged areas include Company, Artificial Intelligence, Outreach, Sales, and Marketing.


  The Prosyo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Prosyo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Prosyo Plans Pricing
  plan_count: 9
  slug: prosyo-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Prosyo API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: prosyo-com-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 48.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.83
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 54.0
    developer_ergonomics: 43.5
    discoverability: 83.9
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Prosyo Domain Security
  slug: prosyo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prosyo-com
tags:
- Company
- Artificial Intelligence
- Outreach
- Sales
- Marketing
website: https://prosyo.com/
---

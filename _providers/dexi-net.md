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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Dexi Agentic Access
  operation_count: 3
  slug: dexi-net-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.dexi.net
  baseurl_source: declared
  description: The Bookmarks API from Dexi — 1 operation(s) for bookmarks.
  name: Dexi Bookmarks API
  slug: dexi-net-bookmarks-api
- baseURL: https://api.dexi.net
  baseurl_source: declared
  description: The Publisher API from Dexi — 2 operation(s) for publisher.
  name: Dexi Publisher API
  slug: dexi-net-publisher-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/dexi-net/agentic-access/dexi-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dexi-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dexi-net/plans/dexi-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dexi-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dexi-net/rules/dexi-net-rules.yml
  title: ''
  type: Spectral
  url: rules/dexi-net-rules.yml
- group: design
  href: https://artifacts.apis.io/dexi-net/json-ld/dexi-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dexi-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/dexi-net/vocabulary/dexi-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dexi-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dexi-net/data-model/dexi-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dexi-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/dexi-net/authentication/dexi-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dexi-net-authentication.yml
- group: operate
  href: https://artifacts.apis.io/dexi-net/lifecycle/dexi-net-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dexi-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dexi-net/lifecycle/dexi-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dexi-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dexi-net/errors/dexi-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dexi-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dexi-net/conformance/dexi-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dexi-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dexi-net/llms/dexi-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dexi-net-llms.txt
- group: other
  href: https://artifacts.apis.io/dexi-net/a2a/dexi-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dexi-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dexi-net/well-known/dexi-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dexi-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/dexi-net/hosts/dexi-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dexi-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/dexi-net/vendors/dexi-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dexi-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dexi.net/terms
- group: operate
  title: ''
  type: Support
  url: https://dexi.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dexi.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://dexi.net/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dexi
- group: start
  title: ''
  type: SignUp
  url: https://app.dexi.net/account/register
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dexi.net/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dexi.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dexi.net\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dexi.net/api/overview
- group: auth
  href: https://artifacts.apis.io/dexi-net/security/dexi-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexi-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dexi.net/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dexi/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dexi/openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dexi/hermes-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dexi/openai-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.dexi.net/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://dexi.net/openapi.json
  - status: null
    url: https://docs.dexi.net/mcp
  - status: 401
    url: https://api.dexi.net/mcp
  - status: 200
    url: https://dexi.net/
  reason: partner-login
  state: gated
created: '2026-11-05'
description: Dexi is a personal knowledge management app that consolidates notes, bookmarks, newsletters, and RSS feeds into a searchable workspace. It offers a free starter tier and aims to streamline research and lifelong learning, with features like tagging, full‑text search, and integration with popular services. The official site dexi.net provides documentation, pricing, and a community blog.
finops:
- has_sources: true
  method: derived
  name: Dexi Finops
  primary_unit: seat
  service_category: ''
  slug: dexi-net-finops
  template: false
image: https://dexi.net/opengraph-image.png?opengraph-image.34lvqa92u32aq.png
json_schemas:
- name: BookmarkSaveResult
  property_count: 4
  slug: dexi-net-bookmark-save-result
- name: PublishedFeed
  property_count: 6
  slug: dexi-net-published-feed
jsonld:
- class_count: 9
  name: Dexi Net Context
  property_count: 19
  slug: dexi-net-context
layout: provider
modified: '2026-11-05'
name: Dexi
nav: Providers
network: true
overview: 'Dexi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Bookmarks API and Publisher API. Tagged areas include Knowledge Management, Personal Productivity, Note Taking, Bookmarking, and RSS-Feeds.


  The Dexi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dexi''s developer surface includes authentication, support, pricing, signup flow, getting-started guide, documentation, API reference, and 26 more developer resources.'
plans:
- name: Dexi Plans Pricing
  plan_count: 3
  slug: dexi-net-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Dexi API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: dexi-net-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.94
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.2
    catalog_earned_first_party: 12.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dexi Authentication
  slug: dexi-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dexi Domain Security
  slug: dexi-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dexi-net
tags:
- Knowledge Management
- Personal Productivity
- Note Taking
- Bookmarking
- RSS-Feeds
website: https://dexi.net/
---

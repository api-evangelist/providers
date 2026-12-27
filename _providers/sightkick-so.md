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
    event_surface_described: documented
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Sightkick Agentic Access
  operation_count: 41
  slug: sightkick-so-agentic-access
  summary_line: 41 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.sightkick.so
  baseurl_source: declared
  description: The key itself
  name: Sightkick Account API
  slug: sightkick-so-account-api
- baseURL: https://api.sightkick.so
  baseurl_source: declared
  description: What the API offers, no key needed
  name: Sightkick Catalog API
  slug: sightkick-so-catalog-api
- baseURL: https://api.sightkick.so
  baseurl_source: declared
  description: Tools that change something, spend an allowance, publish or send
  name: Sightkick Changes API
  slug: sightkick-so-changes-api
- baseURL: https://api.sightkick.so
  baseurl_source: declared
  description: Tools that change nothing
  name: Sightkick Reads API
  slug: sightkick-so-reads-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/sightkick-so/capabilities/sightkick-so-capability-edges.yml
  title: Sightkick Business Capability Map
  type: CapabilityMap
  url: capabilities/sightkick-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sightkick-so/agentic-access/sightkick-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sightkick-so-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sightkick-so/plans/sightkick-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sightkick-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sightkick-so/rules/sightkick-so-rules.yml
  title: ''
  type: Spectral
  url: rules/sightkick-so-rules.yml
- group: design
  href: https://artifacts.apis.io/sightkick-so/json-ld/sightkick-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sightkick-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/sightkick-so/vocabulary/sightkick-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sightkick-so-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sightkick-so/data-model/sightkick-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sightkick-so-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sightkick-so/security/sightkick-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sightkick-so-domain-security.yml
- group: design
  href: https://artifacts.apis.io/sightkick-so/errors/sightkick-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sightkick-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sightkick-so/conformance/sightkick-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sightkick-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sightkick-so/llms/sightkick-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sightkick-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/sightkick-so/well-known/sightkick-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sightkick-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/sightkick-so/hosts/sightkick-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sightkick-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/sightkick-so/vendors/sightkick-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sightkick-so-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://sightkick.so/integrations/webhook
- group: auth
  href: https://artifacts.apis.io/sightkick-so/authentication/sightkick-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sightkick-so-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://sightkick.so/
- group: operate
  title: ''
  type: Support
  url: https://sightkick.so/support
- group: company
  title: ''
  type: Blog
  url: https://sightkick.so/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sightkick.so/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sightkick.so/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sightkick.so/terms
created: '2026-11-24'
description: Sightkick provides an SEO and GEO toolkit for AI agents, offering tools that enable agents to analyze and improve website visibility in AI-driven search. The platform includes a command‑line interface, HTTP API, and integrations with popular AI models such as Claude, ChatGPT, and Gemini. Users can generate free AI visibility reports, access pricing plans, and connect their agents via a unified MCP server. Sightkick aims to help developers and marketers understand how AI perceives their content and optimize for better discovery.
image: https://sightkick.so/og?v=11
json_schemas:
- name: get_search_console.query
  property_count: 14
  slug: sightkick-so-get-search-console-query
- name: research_keywords.competitor
  property_count: 8
  slug: sightkick-so-research-keywords-competitor
- name: research_keywords.gap
  property_count: 8
  slug: sightkick-so-research-keywords-gap
- name: research_keywords.seed
  property_count: 8
  slug: sightkick-so-research-keywords-seed
- name: update_page.create
  property_count: 14
  slug: sightkick-so-update-page-create
- name: update_page.edit
  property_count: 19
  slug: sightkick-so-update-page-edit
jsonld:
- class_count: 120
  name: Sightkick So Context
  property_count: 124
  slug: sightkick-so-context
layout: provider
modified: '2026-11-24'
name: Sightkick
nav: Providers
network: true
overview: 'Sightkick publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Catalog API, Changes API, and 1 more. Tagged areas include SEO, AI Agents, Keyword Research, Content Publishing, and Geo.


  The Sightkick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sightkick''s developer surface includes authentication, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Sightkick Plans Pricing
  plan_count: 4
  slug: sightkick-so-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Sightkick API Rules
  rule_count: 66
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 16
  slug: sightkick-so-rules
score:
  band: developing
  composite: 41.2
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
    base: 41.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.23
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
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
security:
- kind: authentication
  name: Sightkick Authentication
  slug: sightkick-so-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sightkick Domain Security
  slug: sightkick-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sightkick-so
tags:
- SEO
- AI Agents
- Keyword Research
- Content Publishing
- Geo
- Search Visibility
website: https://sightkick.so/
---

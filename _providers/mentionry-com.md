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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Mentionry Agentic Access
  operation_count: 9
  slug: mentionry-com-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://mentionry.com
  baseurl_source: declared
  description: The Actions API from Mentionry — 1 operation(s) for actions.
  name: Mentionry Actions API
  slug: mentionry-com-actions-api
- baseURL: https://mentionry.com
  baseurl_source: declared
  description: The Brand API from Mentionry — 1 operation(s) for brand.
  name: Mentionry Brand API
  slug: mentionry-com-brand-api
- baseURL: https://mentionry.com
  baseurl_source: declared
  description: The Deployments API from Mentionry — 1 operation(s) for deployments.
  name: Mentionry Deployments API
  slug: mentionry-com-deployments-api
- baseURL: https://mentionry.com
  baseurl_source: declared
  description: The Jobs API from Mentionry — 1 operation(s) for jobs.
  name: Mentionry Jobs API
  slug: mentionry-com-jobs-api
- baseURL: https://mentionry.com
  baseurl_source: declared
  description: The Reviews API from Mentionry — 1 operation(s) for reviews.
  name: Mentionry Reviews API
  slug: mentionry-com-reviews-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/mentionry-com/agentic-access/mentionry-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mentionry-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mentionry-com/plans/mentionry-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mentionry-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mentionry-com/rules/mentionry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mentionry-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mentionry-com/json-ld/mentionry-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mentionry-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mentionry-com/vocabulary/mentionry-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mentionry-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mentionry-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mentionry-com/data-model/mentionry-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mentionry-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mentionry-com/conventions/mentionry-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mentionry-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mentionry-com/conventions/mentionry-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mentionry-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mentionry-com/errors/mentionry-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mentionry-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mentionry-com/conformance/mentionry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mentionry-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mentionry-com/llms/mentionry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentionry-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mentionry-com/mcp/mentionry-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mentionry-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/mentionry-com/hosts/mentionry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mentionry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentionry-com/vendors/mentionry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mentionry-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentionry.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentionry.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mentionry.com/pricing
- group: start
  title: ''
  type: Login
  url: https://mentionry.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://mentionry.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://mentionry.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/mentionry-com/authentication/mentionry-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mentionry-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mentionry-com/security/mentionry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentionry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentionry.com/
created: '2026-11-18'
description: Mentionry provides an AI‑powered visibility tracking and SEO insights platform that helps brands monitor where they appear in AI‑driven search results, track citations, and discover opportunities for improvement. The service offers features such as answer‑engine insights, prompt volume analytics, website monitoring, AI‑generated marketing agents, and knowledge‑base management, targeting marketers and agencies seeking to optimize their presence across emerging AI search engines.
image: https://mentionry.com/og
json_schemas:
- name: ActionCurrent
  property_count: 8
  slug: mentionry-com-action-current
- name: SavedRead
  property_count: 9
  slug: mentionry-com-saved-read
jsonld:
- class_count: 3
  name: Mentionry Com Context
  property_count: 18
  slug: mentionry-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mentionry.com.
  name: Mentionry MCP Server
  slug: mentionry-com-mcp-yml
modified: '2026-11-18'
name: Mentionry
nav: Providers
network: true
overview: 'Mentionry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Actions API, Brand API, Deployments API, and 2 more. Tagged areas include Artificial Intelligence, SEO, Marketing, Visibility, and Analytics.


  The Mentionry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mentionry''s developer surface includes pricing, documentation, API reference, authentication, and 20 more developer resources.'
plans:
- name: Mentionry Plans Pricing
  plan_count: 5
  slug: mentionry-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Mentionry API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: mentionry-com-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.41
  coverage:
    artifact_dirs: 23
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mentionry-com/mentionry-com-2026-12-08T230743.png
security:
- kind: authentication
  name: Mentionry Authentication
  slug: mentionry-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mentionry Domain Security
  slug: mentionry-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: mentionry-com-main
  slug: mentionry-com-main
  url: https://artifacts.apis.io/mentionry-com/skills/mentionry-com-main.md
slug: mentionry-com
tags:
- Artificial Intelligence
- SEO
- Marketing
- Visibility
- Analytics
website: https://mentionry.com/
---

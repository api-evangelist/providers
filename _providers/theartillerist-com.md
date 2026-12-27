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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Artillerist Agentic Access
  operation_count: 5
  slug: theartillerist-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://theartillerist.com
  baseurl_source: declared
  description: The Commission Quotes API from The Artillerist — 5 operation(s) for commission quotes.
  name: The Artillerist Commission Quotes API
  slug: theartillerist-com-commission-quotes-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/theartillerist-com/agentic-access/theartillerist-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/theartillerist-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/theartillerist-com/plans/theartillerist-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theartillerist-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/theartillerist-com/rules/theartillerist-com-rules.yml
  title: ''
  type: Spectral
  url: rules/theartillerist-com-rules.yml
- group: design
  href: https://artifacts.apis.io/theartillerist-com/json-ld/theartillerist-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/theartillerist-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/theartillerist-com/vocabulary/theartillerist-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theartillerist-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/theartillerist-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/theartillerist-com/data-model/theartillerist-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/theartillerist-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/theartillerist-com/authentication/theartillerist-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/theartillerist-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/theartillerist-com/errors/theartillerist-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theartillerist-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theartillerist-com/conformance/theartillerist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theartillerist-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theartillerist-com/llms/theartillerist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theartillerist-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theartillerist-com/mcp/theartillerist-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theartillerist-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/theartillerist-com/hosts/theartillerist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theartillerist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theartillerist-com/vendors/theartillerist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theartillerist-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theartillerist.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://theartillerist.com/category/news
- group: auth
  href: https://artifacts.apis.io/theartillerist-com/security/theartillerist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theartillerist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theartillerist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://theartillerist.com/agent-services
- group: docs
  title: ''
  type: APIReference
  url: https://theartillerist.com/api/v1/intelligence/company-snapshot/example.json
- group: start
  title: ''
  type: GettingStarted
  url: https://theartillerist.com/about
- group: company
  title: ''
  type: Blog
  url: https://theartillerist.com/category.php?slug=guides
created: '2026-11-26'
description: The Artillerist is an independent art publication offering guides, buying advice, artist spotlights, and resources to help artists build sustainable creative careers. It provides practical articles, research services, and a paid API for company intelligence and commission pricing data, targeting artists, illustrators, and designers seeking informed decisions in the evolving art market.
image: https://theartillerist.com/assets/the-artillerist-social.png
jsonld:
- class_count: 2
  name: Theartillerist Com Context
  property_count: 13
  slug: theartillerist-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at theartillerist.com.
  name: The Artillerist MCP Server
  slug: theartillerist-com-mcp-yml
modified: '2026-11-26'
name: The Artillerist
nav: Providers
network: true
overview: 'The Artillerist publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Commission Quotes API. Tagged areas include Company, Art, Publication, Guides, and Artists.


  The The Artillerist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Artillerist''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 17 more developer resources.'
plans:
- name: The Artillerist Plans Pricing
  plan_count: 1
  slug: theartillerist-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: The Artillerist API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: theartillerist-com-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.04
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 49.9
    developer_ergonomics: 43.6
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 35.0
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
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: The Artillerist Authentication
  slug: theartillerist-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: The Artillerist Domain Security
  slug: theartillerist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: theartillerist-com-get-commission-quote
  slug: theartillerist-com-get-commission-quote
  url: https://artifacts.apis.io/theartillerist-com/skills/theartillerist-com-get-commission-quote.md
slug: theartillerist-com
tags:
- Company
- Art
- Publication
- Guides
- Artists
website: https://theartillerist.com/
---

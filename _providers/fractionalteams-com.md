---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read a client's published visibility-audit reports and outreach leads; mark leads as handled.
  name: Fractional Teams Portal API
  slug: fractional-teams-portal-api
- baseURL: https://portal.fractionalteams.com/api/v1
  baseurl_source: declared
  description: The scoped read API of the Fractional Teams client portal. Every key belongs to one portal user and
  name: Fractional Teams Portal API API
  slug: fractional-teams-portal-api-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/fractionalteams-com/rules/fractionalteams-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fractionalteams-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fractionalteams-com/json-ld/fractionalteams-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fractionalteams-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fractionalteams-com/vocabulary/fractionalteams-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fractionalteams-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fractionalteams-com/conformance/fractionalteams-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fractionalteams-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/fractionalteams-com/plans/fractionalteams-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fractionalteams-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fractionalteams-com/data-model/fractionalteams-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fractionalteams-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fractionalteams-com/authentication/fractionalteams-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fractionalteams-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fractionalteams-com/errors/fractionalteams-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fractionalteams-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/fractionalteams-com/llms/fractionalteams-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fractionalteams-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fractionalteams-com/a2a/fractionalteams-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fractionalteams-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fractionalteams-com/mcp/fractionalteams-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fractionalteams-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fractionalteams-com/well-known/fractionalteams-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fractionalteams-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fractionalteams-com/hosts/fractionalteams-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fractionalteams-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fractionalteams.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fractionalteams.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://portal.fractionalteams.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://portal.fractionalteams.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.fractionalteams.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://portal.fractionalteams.com/
- group: auth
  href: https://artifacts.apis.io/fractionalteams-com/security/fractionalteams-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fractionalteams-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fractionalteams.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://portal.fractionalteams.com/.well-known/agent-skills/index.json
created: '2026-11-08'
description: Fractional Teams is a digital marketing and product consulting agency that helps B2B tech organisations accelerate business growth. Founded in 2013, the London‑based firm offers services ranging from fractional CXO leadership to demand generation, product management, and cloud platform strategy, supporting technology vendors and industry specialists.
image: https://www.fractionalteams.com/wp-content/uploads/2023/07/Featured-image-HomeNew.png
json_schemas:
- name: Lead
  property_count: 9
  slug: fractionalteams-com-lead
- name: LeadStatus
  property_count: 7
  slug: fractionalteams-com-lead-status
- name: Me
  property_count: 5
  slug: fractionalteams-com-me
- name: PaidMediaAccount
  property_count: 6
  slug: fractionalteams-com-paid-media-account
- name: PaidMediaCampaignHistory
  property_count: 2
  slug: fractionalteams-com-paid-media-campaign-history
- name: ReadinessTarget
  property_count: 4
  slug: fractionalteams-com-readiness-target
jsonld:
- class_count: 17
  name: Fractionalteams Com Context
  property_count: 72
  slug: fractionalteams-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at portal.fractionalteams.com.
  name: Fractional Teams MCP Server
  slug: fractionalteams-com-mcp-yml
modified: '2026-11-08'
name: Fractional Teams
nav: Providers
network: true
overview: 'Fractional Teams publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Portal API API, and 1 more. Tagged areas include Marketing, Product Consulting, CxO Leadership, Lead Generation, and Cloud Strategy.


  The Fractional Teams catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fractional Teams'' developer surface includes authentication, pricing, documentation, engineering blog, API reference, and 17 more developer resources.'
plans:
- name: Fractional Teams Plans Pricing
  plan_count: 1
  slug: fractionalteams-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Fractional Teams API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: fractionalteams-com-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.2
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 36.5
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 42.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fractionalteams-com/fractionalteams-com-2026-12-08T210644.png
security:
- kind: authentication
  name: Fractional Teams Authentication
  slug: fractionalteams-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fractional Teams Domain Security
  slug: fractionalteams-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fractionalteams-com
tags:
- Marketing
- Product Consulting
- CxO Leadership
- Lead Generation
- Cloud Strategy
- Technical Platforms
- Event
website: https://fractionalteams.com/
---

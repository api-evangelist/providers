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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Social Perks Agentic Access
  operation_count: 16
  slug: socialperks-app-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://socialperks.app/api/v1
  baseurl_source: declared
  description: AI-powered campaign generation and recommendations
  name: Social Perks AI API
  slug: socialperks-app-ai-api
- baseURL: https://socialperks.app/api/v1
  baseurl_source: declared
  description: Authentication and session management
  name: Social Perks Auth API
  slug: socialperks-app-auth-api
- baseURL: https://socialperks.app/api/v1
  baseurl_source: declared
  description: Create, launch, and manage campaigns
  name: Social Perks Campaigns API
  slug: socialperks-app-campaigns-api
- baseURL: https://socialperks.app/api/v1
  baseurl_source: declared
  description: Health, status, OpenAPI
  name: Social Perks Infrastructure API
  slug: socialperks-app-infrastructure-api
- baseURL: https://socialperks.app/api/v1
  baseurl_source: declared
  description: Public reference data — pricing, actions, benchmarks
  name: Social Perks Reference API
  slug: socialperks-app-reference-api
- baseURL: https://socialperks.app/api/v1
  baseurl_source: declared
  description: Submit and review proof of completed actions
  name: Social Perks Submissions API
  slug: socialperks-app-submissions-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/socialperks-app/capabilities/socialperks-app-capability-edges.yml
  title: Social Perks Business Capability Map
  type: CapabilityMap
  url: capabilities/socialperks-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/socialperks-app/agentic-access/socialperks-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socialperks-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/socialperks-app/plans/socialperks-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialperks-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socialperks-app/rules/socialperks-app-rules.yml
  title: ''
  type: Spectral
  url: rules/socialperks-app-rules.yml
- group: design
  href: https://artifacts.apis.io/socialperks-app/json-ld/socialperks-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socialperks-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/socialperks-app/vocabulary/socialperks-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socialperks-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/socialperks-app/data-model/socialperks-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socialperks-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/socialperks-app/changelog/socialperks-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/socialperks-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/socialperks-app/errors/socialperks-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socialperks-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socialperks-app/conformance/socialperks-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialperks-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/socialperks-app/llms/socialperks-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialperks-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialperks-app/mcp/socialperks-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/socialperks-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/socialperks-app/well-known/socialperks-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socialperks-app-security.txt
- group: agent
  href: https://artifacts.apis.io/socialperks-app/well-known/socialperks-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialperks-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialperks-app/hosts/socialperks-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialperks-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialperks-app/vendors/socialperks-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialperks-app-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://socialperks.app/guides
- group: docs
  title: ''
  type: APIReference
  url: https://socialperks.app/changelog
- group: auth
  href: https://artifacts.apis.io/socialperks-app/authentication/socialperks-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialperks-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/socialperks-app/security/socialperks-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socialperks-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialperks-app/security/socialperks-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialperks-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialperks.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://socialperks.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://socialperks.app/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://socialperks.app/status
- group: auth
  title: ''
  type: Security
  url: https://socialperks.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialperks.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialperks.app/terms
- group: operate
  title: ''
  type: Support
  url: https://socialperks.app/contact
created: '2026-11-25'
description: Social Perks is a San Francisco‑based platform that enables businesses to turn their happiest customers into marketing advocates. By rewarding customers for sharing posts, reviews, and referrals across 15 social platforms, the service provides authentic word‑of‑mouth promotion while handling FTC compliance, fraud detection, and analytics. The platform offers tiered campaigns, a dashboard for managing rewards, and API access for integration.
image: https://socialperks.app/api/og/default
json_schemas:
- name: Action
  property_count: 10
  slug: socialperks-app-action
- name: PricingEstimate
  property_count: 5
  slug: socialperks-app-pricing-estimate
- name: SuccessEnvelope
  property_count: 2
  slug: socialperks-app-success-envelope
jsonld:
- class_count: 5
  name: Socialperks App Context
  property_count: 22
  slug: socialperks-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at socialperks.app.
  name: Social Perks MCP Server
  slug: socialperks-app-mcp-yml
modified: '2026-11-25'
name: Social Perks
nav: Providers
network: true
overview: 'Social Perks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including AI API, Auth API, Campaigns API, and 3 more. Tagged areas include Marketing, Social Media, Customer Loyalty, Software-as-a-Service, and San Francisco.


  The Social Perks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Social Perks'' developer surface includes changelog, documentation, API reference, authentication, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: Social Perks Plans Pricing
  plan_count: 4
  slug: socialperks-app-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Social Perks API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: socialperks-app-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 67.1
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Social Perks Authentication
  slug: socialperks-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Social Perks Domain Security
  slug: socialperks-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Social Perks Vulnerability Disclosure
  slug: socialperks-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: socialperks-app
tags:
- Marketing
- Social Media
- Customer Loyalty
- Software-as-a-Service
- San Francisco
website: https://socialperks.app/
---

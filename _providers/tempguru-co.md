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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: TempGuru Agentic Access
  operation_count: 10
  slug: tempguru-co-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.tempguru.co
  baseurl_source: declared
  description: State compliance plus published booking and procurement policies.
  name: TempGuru Compliance API
  slug: tempguru-co-compliance-api
- baseURL: https://mcp.tempguru.co
  baseurl_source: declared
  description: List configured market entries and event staffing roles.
  name: TempGuru Discovery API
  slug: tempguru-co-discovery-api
- baseURL: https://mcp.tempguru.co
  baseurl_source: declared
  description: Service health and metadata.
  name: TempGuru Operational API
  slug: tempguru-co-operational-api
- baseURL: https://mcp.tempguru.co
  baseurl_source: declared
  description: Availability lead time and per-role pricing for a specific market.
  name: TempGuru Planning API
  slug: tempguru-co-planning-api
- baseURL: https://mcp.tempguru.co
  baseurl_source: declared
  description: 'The API''s single write operation: submit a staffing quote request for human review. Opt-in, no reservation, no payment.'
  name: TempGuru Quote Submission API
  slug: tempguru-co-quote-submission-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/tempguru-co/agentic-access/tempguru-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tempguru-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tempguru-co/plans/tempguru-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tempguru-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tempguru-co/rules/tempguru-co-rules.yml
  title: ''
  type: Spectral
  url: rules/tempguru-co-rules.yml
- group: design
  href: https://artifacts.apis.io/tempguru-co/json-ld/tempguru-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tempguru-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/tempguru-co/vocabulary/tempguru-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tempguru-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tempguru-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tempguru-co/data-model/tempguru-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tempguru-co-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://tempguru.co/privacy-policy
- group: design
  href: https://artifacts.apis.io/tempguru-co/errors/tempguru-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tempguru-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tempguru-co/conformance/tempguru-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tempguru-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tempguru-co/llms/tempguru-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tempguru-co-llms.txt
- group: other
  href: https://artifacts.apis.io/tempguru-co/a2a/tempguru-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tempguru-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tempguru-co/mcp/tempguru-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tempguru-co-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tempguru-co/well-known/tempguru-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tempguru-co-security.txt
- group: auth
  href: https://artifacts.apis.io/tempguru-co/well-known/tempguru-co-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tempguru-co-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/tempguru-co/well-known/tempguru-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tempguru-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/tempguru-co/hosts/tempguru-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tempguru-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/tempguru-co/vendors/tempguru-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tempguru-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tempguru.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tempguru.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tempguru.co/staffing/pricing
- group: company
  title: ''
  type: Blog
  url: https://tempguru.co/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.tempguru.co/
- group: docs
  title: ''
  type: APIReference
  url: https://tempguru.co/llms.txt
- group: auth
  href: https://artifacts.apis.io/tempguru-co/security/tempguru-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tempguru-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tempguru-co/security/tempguru-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempguru-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tempguru.co/
created: '2026-11-26'
description: TempGuru is an event staffing agency operating across the United States and Canada, connecting event organizers with local partner agencies to provide qualified staff for a wide range of events. The platform allows clients to request staff by specifying city, roles, dates, and headcount, while TempGuru coordinates logistics, compliance, and local partner management to ensure reliable event execution. Through its portal, TempGuru offers tools for staffing requests, rate indexes, and insights into regional staffing markets, supporting both corporate and private events.
image: https://tempguru.co/assets/images/shared/tempguru-default-social.webp
json_schemas:
- name: AvailabilityResponse
  property_count: 17
  slug: tempguru-co-availability-response
- name: ComplianceResponse
  property_count: 19
  slug: tempguru-co-compliance-response
- name: PoliciesResponse
  property_count: 12
  slug: tempguru-co-policies-response
- name: PricingResponse
  property_count: 14
  slug: tempguru-co-pricing-response
- name: QuoteRequestConfirmation
  property_count: 6
  slug: tempguru-co-quote-request-confirmation
- name: QuoteRequestInput
  property_count: 24
  slug: tempguru-co-quote-request-input
jsonld:
- class_count: 20
  name: Tempguru Co Context
  property_count: 123
  slug: tempguru-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tempguru.co.
  name: TempGuru MCP Server
  slug: tempguru-co-mcp-yml
modified: '2026-11-26'
name: TempGuru
nav: Providers
network: true
overview: 'TempGuru publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Compliance API, Discovery API, Operational API, and 2 more. Tagged areas include Staffing, Event Management, US, Canada, and Marketplace.


  The TempGuru catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TempGuru''s developer surface includes pricing, engineering blog, documentation, API reference, and 23 more developer resources.'
plans:
- name: TempGuru Plans Pricing
  plan_count: 5
  slug: tempguru-co-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: TempGuru API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 4
  slug: tempguru-co-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 11.0
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TempGuru Domain Security
  slug: tempguru-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TempGuru Vulnerability Disclosure
  slug: tempguru-co-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: tempguru-co-quote-submission
  slug: tempguru-co-quote-submission
  url: https://artifacts.apis.io/tempguru-co/skills/tempguru-co-quote-submission.md
slug: tempguru-co
tags:
- Staffing
- Event Management
- US
- Canada
- Marketplace
website: https://tempguru.co/
---

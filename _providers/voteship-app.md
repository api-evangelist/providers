---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: VoteShip Agentic Access
  operation_count: 55
  slug: voteship-app-agentic-access
  summary_line: 55 operations · 34 acting
api_count: 1
apis:
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Activity API from VoteShip, for activity.
  name: VoteShip Activity API
  slug: voteship-app-activity-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Ai API from VoteShip, for ai.
  name: VoteShip AI API
  slug: voteship-app-ai-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Analytics API from VoteShip, for analytics.
  name: VoteShip Analytics API
  slug: voteship-app-analytics-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Import API from VoteShip, for import.
  name: VoteShip Import API
  slug: voteship-app-import-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Integrations API from VoteShip, for integrations.
  name: VoteShip Integrations API
  slug: voteship-app-integrations-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Posts API from VoteShip, for posts.
  name: VoteShip Posts API
  slug: voteship-app-posts-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Releases API from VoteShip, for releases.
  name: VoteShip Releases API
  slug: voteship-app-releases-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Roadmap API from VoteShip, for roadmap.
  name: VoteShip Roadmap API
  slug: voteship-app-roadmap-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Tags API from VoteShip, for tags.
  name: VoteShip Tags API
  slug: voteship-app-tags-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The Users API from VoteShip, for users.
  name: VoteShip Users API
  slug: voteship-app-users-api
- baseURL: https://app.voteship.app/api/v1
  baseurl_source: declared
  description: The VoteShip API API from VoteShip, for voteship api.
  name: VoteShip VoteShip API
  slug: voteship-app-voteship-api-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/voteship-app/capabilities/voteship-app-capability-edges.yml
  title: VoteShip Business Capability Map
  type: CapabilityMap
  url: capabilities/voteship-app-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://voteship.app/pricing.md
- group: agent
  href: https://artifacts.apis.io/voteship-app/agentic-access/voteship-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voteship-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/voteship-app/plans/voteship-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voteship-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voteship-app/rules/voteship-app-rules.yml
  title: ''
  type: Spectral
  url: rules/voteship-app-rules.yml
- group: design
  href: https://artifacts.apis.io/voteship-app/json-ld/voteship-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voteship-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/voteship-app/vocabulary/voteship-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voteship-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/voteship-app/data-model/voteship-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voteship-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/voteship-app/conventions/voteship-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voteship-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/voteship-app/security/voteship-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/voteship-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voteship-app/authentication/voteship-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voteship-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/voteship-app/errors/voteship-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voteship-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voteship-app/conformance/voteship-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voteship-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voteship-app/llms/voteship-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voteship-app-llms.txt
- group: build
  href: https://artifacts.apis.io/voteship-app/mcp/voteship-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/voteship-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/voteship-app/mcp/voteship-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voteship-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-ws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voteship-app-ws-security.txt
- group: auth
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-webservices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voteship-app-webservices-security.txt
- group: auth
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voteship-app-security.txt
- group: auth
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-devportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voteship-app-devportal-security.txt
- group: auth
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voteship-app-app-security.txt
- group: auth
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voteship-app-apidocs-security.txt
- group: auth
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voteship-app-api-security.txt
- group: auth
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voteship-app-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/voteship-app/well-known/voteship-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voteship-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/voteship-app/hosts/voteship-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voteship-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/voteship-app/vendors/voteship-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voteship-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://voteship.app/login
- group: docs
  title: ''
  type: APIReference
  url: https://voteship.app/developers
- group: auth
  href: https://artifacts.apis.io/voteship-app/security/voteship-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voteship-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voteship-app/security/voteship-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voteship-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voteship.app/
- group: docs
  title: ''
  type: Documentation
  url: https://voteship.app/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voteship.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voteship.app/privacy
- group: company
  title: ''
  type: Blog
  url: https://voteship.app/blog
- group: company
  title: ''
  type: About
  url: https://voteship.app/about
- group: operate
  title: ''
  type: Contact
  url: https://voteship.app/contact
created: '2026-11-28'
description: VoteShip is an AI‑powered feature request management platform that helps product teams collect user feedback, automatically detect duplicate ideas, prioritize requests by revenue impact, and ship features efficiently. It offers a full REST API, real‑time webhooks, and integrations with tools like Stripe, enabling teams to close the feedback loop without vendor lock‑in. The service includes free plans, transparent pricing, and a developer portal for easy integration.
image: https://voteship.app/opengraph-image?ec48713524682a80
json_schemas:
- name: ActivityEntry
  property_count: 6
  slug: voteship-app-activity-entry
- name: BoardUser
  property_count: 6
  slug: voteship-app-board-user
- name: Pagination
  property_count: 6
  slug: voteship-app-pagination
- name: Post
  property_count: 9
  slug: voteship-app-post
- name: Release
  property_count: 7
  slug: voteship-app-release
- name: Vote
  property_count: 6
  slug: voteship-app-vote
jsonld:
- class_count: 9
  name: Voteship App Context
  property_count: 43
  slug: voteship-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.voteship.app.
  name: VoteShip MCP Server
  slug: voteship-app-mcp-yml
modified: '2026-11-28'
name: VoteShip
nav: Providers
network: true
overview: 'VoteShip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activity API, AI API, Analytics API, and 8 more. Tagged areas include Artificial Intelligence, Feedback, Product Management, Software-as-a-Service, and Feature Prioritization.


  The VoteShip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VoteShip''s developer surface includes pricing, authentication, API reference, documentation, engineering blog, and 33 more developer resources.'
plans:
- name: VoteShip Plans Pricing
  plan_count: 4
  slug: voteship-app-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: VoteShip API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 6
  slug: voteship-app-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.85
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 30.2
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VoteShip Authentication
  slug: voteship-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VoteShip Domain Security
  slug: voteship-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VoteShip Vulnerability Disclosure
  slug: voteship-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: voteship-app
tags:
- Artificial Intelligence
- Feedback
- Product Management
- Software-as-a-Service
- Feature Prioritization
website: https://voteship.app/
---

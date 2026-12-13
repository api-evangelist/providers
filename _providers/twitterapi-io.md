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
    agent_skills: verified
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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: TwitterAPI.io Agentic Access
  operation_count: 76
  slug: twitterapi-io-agentic-access
  summary_line: 76 operations · 40 acting
api_count: 1
apis:
- baseURL: https://api.twitterapi.io
  baseurl_source: declared
  description: The Oapi API from TwitterAPI.io — 8 operation(s) for oapi.
  name: TwitterAPI.io Oapi API
  slug: twitterapi-io-oapi-api
- baseURL: https://api.twitterapi.io
  baseurl_source: declared
  description: The Plants API from TwitterAPI.io — 1 operation(s) for plants.
  name: TwitterAPI.io Plants API
  slug: twitterapi-io-plants-api
- baseURL: https://api.twitterapi.io
  baseurl_source: declared
  description: The Twitter API from TwitterAPI.io — 67 operation(s) for twitter.
  name: TwitterAPI.io Twitter API
  slug: twitterapi-io-twitter-api
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/twitterapi-io/finops/twitterapi-io-finops.yml
  title: ''
  type: FinOps
  url: finops/twitterapi-io-finops.yml
- group: agent
  href: https://artifacts.apis.io/twitterapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/twitterapi-io/mcp/twitterapi-io-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/twitterapi-io-hosted-mcp.yml
- group: build
  href: https://artifacts.apis.io/twitterapi-io/integrations/twitterapi-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/twitterapi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/twitterapi-io/capabilities/twitterapi-io-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/twitterapi-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/twitterapi-io/mcp/twitterapi-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/twitterapi-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/twitterapi-io/agentic-access/twitterapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/twitterapi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/twitterapi-io/rate-limits/twitterapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/twitterapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/twitterapi-io/plans/twitterapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twitterapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/twitterapi-io/rules/twitterapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/twitterapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/twitterapi-io/json-ld/twitterapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/twitterapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/twitterapi-io/vocabulary/twitterapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twitterapi-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/twitterapi-io/data-model/twitterapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/twitterapi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/twitterapi-io/conventions/twitterapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/twitterapi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/twitterapi-io/authentication/twitterapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twitterapi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/twitterapi-io/errors/twitterapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/twitterapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/twitterapi-io/conformance/twitterapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twitterapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/twitterapi-io/llms/twitterapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twitterapi-io-llms.txt
- group: other
  href: https://artifacts.apis.io/twitterapi-io/a2a/twitterapi-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/twitterapi-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/twitterapi-io/well-known/twitterapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/twitterapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/twitterapi-io/hosts/twitterapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/twitterapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/twitterapi-io/vendors/twitterapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/twitterapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/twitterapi-io/packages/twitterapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/twitterapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/twitterapi-io/packages/twitterapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/twitterapi-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://twitterapi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twitterapi.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://twitterapi.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.twitterapi.io/quickstart
- group: auth
  href: https://artifacts.apis.io/twitterapi-io/security/twitterapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twitterapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twitterapi.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.twitterapi.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.twitterapi.io/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.twitterapi.io/pricing
- group: commercial
  href: https://artifacts.apis.io/twitterapi-io/terms/twitterapi-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/twitterapi-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/twitterapi-io/privacy/twitterapi-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twitterapi-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/twitterapi-io/eligibility/twitterapi-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/twitterapi-io-eligibility.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://twitterapi.io/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.twitterapi.io/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.twitterapi.io/.well-known/skills/index.json
created: '2026-10-29'
description: TwitterAPI.io provides a third‑party REST API that mirrors X (formerly Twitter) data, offering endpoints for tweets, users, and analytics. The service includes comprehensive documentation at https://docs.twitterapi.io, an MCP portal at https://mcp.twitterapi.io/mcp, and public pricing information. It aims to give developers reliable access to X data without direct platform restrictions, supporting both traditional applications and AI agents with predictable per‑call pricing, no minimum spend, and detailed usage metrics.
finops:
- has_sources: true
  method: derived
  name: TwitterAPI.io Finops
  primary_unit: ''
  service_category: ''
  slug: twitterapi-io-finops
  template: true
image: https://twitterapi.io/api/og
json_schemas:
- name: SpacesDetail
  property_count: 12
  slug: twitterapi-io-spaces-detail
- name: TweetFilterRule
  property_count: 4
  slug: twitterapi-io-tweet-filter-rule
- name: Tweet
  property_count: 24
  slug: twitterapi-io-tweet
- name: UserAbout
  property_count: 9
  slug: twitterapi-io-user-about
- name: UserInfo
  property_count: 30
  slug: twitterapi-io-user-info
- name: UserProfileSnake
  property_count: 22
  slug: twitterapi-io-user-profile-snake
jsonld:
- class_count: 11
  name: Twitterapi Io Context
  property_count: 89
  slug: twitterapi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.twitterapi.io.
  name: TwitterAPI.io MCP Server
  slug: twitterapi-io-hosted-mcp-yml
modified: '2026-10-29'
name: TwitterAPI.io
nav: Providers
network: true
overview: 'TwitterAPI.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Oapi API, Plants API, and Twitter API. Tagged areas include Company, xAPI, Data Provider, REST, and Third Party.


  The TwitterAPI.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TwitterAPI.io''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, pricing, and 33 more developer resources.'
plans:
- name: TwitterAPI.io Plans Pricing
  plan_count: 1
  slug: twitterapi-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: TwitterAPI.io Rate Limits
  slug: twitterapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: TwitterAPI.io API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 7
  slug: twitterapi-io-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.98
  coverage:
    artifact_dirs: 37
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 50.6
    discoverability: 91.7
    operational_transparency: 28.6
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/twitterapi-io/twitterapi-io-2026-11-03T145318.png
security:
- kind: authentication
  name: TwitterAPI.io Authentication
  slug: twitterapi-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TwitterAPI.io Domain Security
  slug: twitterapi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: twitterapi-io-get-user-info-and-last-tweets
  slug: twitterapi-io-get-user-info-and-last-tweets
- name: twitterapi-io-manage-tweet-filter-rules
  slug: twitterapi-io-manage-tweet-filter-rules
slug: twitterapi-io
tags:
- Company
- xAPI
- Data Provider
- REST
- Third Party
website: https://twitterapi.io
---

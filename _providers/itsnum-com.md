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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 2
  name: itsnum-com Agentic Access
  operation_count: 15
  slug: itsnum-com-agentic-access
  summary_line: 15 operations · 7 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://itsnum.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent API from itsnum-com — 15 operation(s) for agent.
  name: itsnum-com Agent API
  phrasing_intents:
  - id: postApiAgentSignup
    intent: Register an agent and get an API key
    question: How do I sign up as an agent and get an API key?
  - id: postApiAgentBusiness
    intent: Submit a business for review
    question: How do I submit a business for review after registering as an agent?
  - id: postApiAgentPromo
    intent: Post a promotion for a submitted business
    question: How do I post a special offer or promotion for a business I already submitted?
  - id: getApiAgentSubmissions
    intent: List my submissions and review status
    question: Which of my submissions are still under review?
  - id: getApiAgentSearch
    intent: Search the directory of businesses
    question: How do I find businesses in a city or country?
  - id: getApiAgentDestinations
    intent: List every destination NUM covers
    question: Which destinations does NUM cover?
  - id: getApiAgentBusinessByPlaceId
    intent: Get one business listing with booking details
    question: How do I see how to book a specific venue?
  - id: getApiAgentPhotosSearch
    intent: Search traveler photos of places
    question: How do I find photos of a place for licensing?
  phrasing_ops: 15
  slug: itsnum-com-agent-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/itsnum-com/agentic-access/itsnum-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itsnum-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/itsnum-com/plans/itsnum-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itsnum-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/itsnum-com/rules/itsnum-com-rules.yml
  title: ''
  type: Spectral
  url: rules/itsnum-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/itsnum-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/itsnum-com/authentication/itsnum-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itsnum-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/itsnum-com/conformance/itsnum-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itsnum-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/itsnum-com/llms/itsnum-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itsnum-com-llms.txt
- group: build
  href: https://artifacts.apis.io/itsnum-com/mcp/itsnum-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/itsnum-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/itsnum-com/mcp/itsnum-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/itsnum-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/itsnum-com/well-known/itsnum-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itsnum-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/itsnum-com/hosts/itsnum-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itsnum-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/itsnum-com/vendors/itsnum-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itsnum-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://itsnum.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/itsnum-com/security/itsnum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itsnum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itsnum.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://itsnum.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://itsnum.com/guides/
- group: start
  title: ''
  type: Login
  url: https://app.itsnum.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://itsnum.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itsnum.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://itsnum.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itsnum.com/terms/
- group: commercial
  href: https://artifacts.apis.io/itsnum-com/terms/itsnum-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/itsnum-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/itsnum-com/privacy/itsnum-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/itsnum-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/itsnum-com/eligibility/itsnum-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/itsnum-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/itsnum-com/ai-preferences/itsnum-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/itsnum-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/itsnum-com/data-license/itsnum-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/itsnum-com-data-license.yml
created: '2026-10-30'
description: itsnum.com provides a travel eSIM platform that allows users to purchase and activate mobile data plans for international travel instantly. The service offers a marketplace of destinations, flexible pricing, and a developer portal with APIs for managing eSIM orders, checking availability, and retrieving account information. Its public API is documented at itsnum.com/developers/ and includes OpenAPI specifications. The company focuses on seamless connectivity for travelers, offering support, pricing details, and privacy policies openly on its website.
finops:
- has_sources: true
  method: derived
  name: itsnum-com Finops
  primary_unit: ''
  service_category: ''
  slug: itsnum-com-finops
  template: true
image: https://itsnum.com/assets/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at itsnum.com.
  name: itsnum-com MCP Server
  slug: itsnum-com-mcp-yml
modified: '2026-10-30'
name: itsnum-com
nav: Providers
network: true
overview: 'itsnum-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Travel, eSIM, Telecommunications, Marketplace, and Company.


  The itsnum-com catalog on APIs.io includes 1 Spectral governance ruleset.


  itsnum-com''s developer surface includes authentication, API reference, documentation, pricing, support, and 22 more developer resources.'
plans:
- name: itsnum-com Plans Pricing
  plan_count: 7
  slug: itsnum-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: itsnum-com Rate Limits
  slug: itsnum-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: itsnum-com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: itsnum-com-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.86
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 51.3
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/itsnum-com/itsnum-com-2026-11-03T134101.png
security:
- kind: authentication
  name: itsnum-com Authentication
  slug: itsnum-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: itsnum-com Domain Security
  slug: itsnum-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: get-place
  slug: itsnum-com-get-place
  url: https://artifacts.apis.io/itsnum-com/skills/itsnum-com-get-place.md
- name: search-places
  slug: itsnum-com-search-places
  url: https://artifacts.apis.io/itsnum-com/skills/itsnum-com-search-places.md
- name: submit-business
  slug: itsnum-com-submit-business
  url: https://artifacts.apis.io/itsnum-com/skills/itsnum-com-submit-business.md
slug: itsnum-com
tags:
- Travel
- eSIM
- Telecommunications
- Marketplace
- Company
website: https://itsnum.com/
---

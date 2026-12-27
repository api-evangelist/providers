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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Pentonym Agentic Access
  operation_count: 26
  slug: pentonym-com-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Account API from Pentonym — 1 operation(s) for account.
  name: Pentonym Account API
  slug: pentonym-com-account-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Billing API from Pentonym — 2 operation(s) for billing.
  name: Pentonym Billing API
  slug: pentonym-com-billing-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Classify API from Pentonym — 1 operation(s) for classify.
  name: Pentonym Classify API
  slug: pentonym-com-classify-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Connect API from Pentonym — 1 operation(s) for connect.
  name: Pentonym Connect API
  slug: pentonym-com-connect-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Health API from Pentonym — 1 operation(s) for health.
  name: Pentonym Health API
  slug: pentonym-com-health-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Matters API from Pentonym — 4 operation(s) for matters.
  name: Pentonym Matters API
  slug: pentonym-com-matters-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Mcp API from Pentonym — 2 operation(s) for mcp.
  name: Pentonym MCP API
  slug: pentonym-com-mcp-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Oauth API from Pentonym — 3 operation(s) for oauth.
  name: Pentonym OAuth API
  slug: pentonym-com-oauth-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Screen API from Pentonym — 1 operation(s) for screen.
  name: Pentonym Screen API
  slug: pentonym-com-screen-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The V API from Pentonym — 1 operation(s) for v.
  name: Pentonym V API
  slug: pentonym-com-v-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The Watch API from Pentonym — 2 operation(s) for watch.
  name: Pentonym Watch API
  slug: pentonym-com-watch-api
- baseURL: https://api.pentonym.com
  baseurl_source: declared
  description: The .well Known API from Pentonym — 5 operation(s) for .well known.
  name: Pentonym .well Known API
  slug: pentonym-com-well-known-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/pentonym-com/capabilities/pentonym-com-capability-edges.yml
  title: Pentonym Business Capability Map
  type: CapabilityMap
  url: capabilities/pentonym-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pentonym-com/agentic-access/pentonym-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pentonym-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pentonym-com/plans/pentonym-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pentonym-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pentonym-com/rules/pentonym-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pentonym-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pentonym-com/json-ld/pentonym-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pentonym-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pentonym-com/vocabulary/pentonym-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pentonym-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pentonym-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pentonym-com/data-model/pentonym-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pentonym-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pentonym-com/errors/pentonym-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pentonym-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pentonym-com/conformance/pentonym-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pentonym-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/pentonym-com/mcp/pentonym-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pentonym-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pentonym-com/mcp/pentonym-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pentonym-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pentonym-com/well-known/pentonym-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pentonym-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pentonym-com/hosts/pentonym-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pentonym-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://pentonym.com/login
- group: auth
  href: https://artifacts.apis.io/pentonym-com/authentication/pentonym-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pentonym-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pentonym-com/security/pentonym-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pentonym-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pentonym.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pentonym.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://pentonym.com/trademark-search-api
- group: commercial
  title: ''
  type: Pricing
  url: https://pentonym.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pentonym.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pentonym.com/privacy
created: '2026-11-20'
description: Pentonym provides a US & EU trademark and brand-name clearance platform, offering API and MCP services that check trademarks, domains, handles, web use, and cultural factors. It delivers signed, verifiable verdicts via a REST API, enabling developers and AI tools to ensure name safety before launch. The service includes monitoring, renewal alerts, and filing assistance, with free checks and paid plans for deeper analysis.
json_schemas:
- name: AdvanceRequest
  property_count: 12
  slug: pentonym-com-advance-request
- name: Body_authorize_submit_oauth_authorize_post
  property_count: 8
  slug: pentonym-com-body-authorize-submit-oauth-authorize-post
- name: CheckoutRequest
  property_count: 3
  slug: pentonym-com-checkout-request
- name: CreateMatterRequest
  property_count: 7
  slug: pentonym-com-create-matter-request
- name: ScreenRequest
  property_count: 10
  slug: pentonym-com-screen-request
- name: WatchRequest
  property_count: 3
  slug: pentonym-com-watch-request
jsonld:
- class_count: 12
  name: Pentonym Com Context
  property_count: 51
  slug: pentonym-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pentonym.com.
  name: Pentonym MCP Server
  slug: pentonym-com-mcp-yml
modified: '2026-11-20'
name: Pentonym
nav: Providers
network: true
overview: 'Pentonym publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Billing API, Classify API, and 9 more. Tagged areas include Company, Trademarks, Branding, and Clearance.


  The Pentonym catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pentonym''s developer surface includes authentication, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: Pentonym Plans Pricing
  plan_count: 4
  slug: pentonym-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Pentonym API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 3
  slug: pentonym-com-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 62.6
    developer_ergonomics: 29.7
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pentonym Authentication
  slug: pentonym-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Pentonym Domain Security
  slug: pentonym-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: pentonym-com-create-advance-matter
  slug: pentonym-com-create-advance-matter
  url: https://artifacts.apis.io/pentonym-com/skills/pentonym-com-create-advance-matter.md
slug: pentonym-com
tags:
- Company
- Trademarks
- Branding
- Clearance
website: https://pentonym.com/
---

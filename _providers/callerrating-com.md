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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CallerRating Agentic Access
  operation_count: 7
  slug: callerrating-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server with read-only phone-number lookup tools (lookup a number, its reviews, latest reviews, most searched numbers, areas and carriers). No sign-in.
  name: CallerRating MCP Server
  slug: callerrating-mcp-server
- description: Agent2Agent (A2A) JSON-RPC endpoint that answers plain-text phone-number questions or skill calls for number lookups, reviews and trending numbers. No sign-in.
  name: CallerRating A2A Agent
  slug: callerrating-a2a-agent
- baseURL: https://callerrating.com/api/v1
  baseurl_source: declared
  description: The feed API from CallerRating, for feed.
  name: CallerRating Feed API
  slug: callerrating-com-feed-api
- baseURL: https://callerrating.com/api/v1
  baseurl_source: declared
  description: The numbers API from CallerRating, for numbers.
  name: CallerRating Numbers API
  slug: callerrating-com-numbers-api
- baseURL: https://callerrating.com/api/v1
  baseurl_source: declared
  description: The places API from CallerRating, for places.
  name: CallerRating Places API
  slug: callerrating-com-places-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/callerrating-com/agentic-access/callerrating-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/callerrating-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/callerrating-com/rate-limits/callerrating-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callerrating-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callerrating-com/plans/callerrating-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callerrating-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callerrating-com/rules/callerrating-com-rules.yml
  title: ''
  type: Spectral
  url: rules/callerrating-com-rules.yml
- group: design
  href: https://artifacts.apis.io/callerrating-com/json-ld/callerrating-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callerrating-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/callerrating-com/vocabulary/callerrating-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callerrating-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/callerrating-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/callerrating-com/data-model/callerrating-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callerrating-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/callerrating-com/conventions/callerrating-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callerrating-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/callerrating-com/authentication/callerrating-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callerrating-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/callerrating-com/lifecycle/callerrating-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callerrating-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callerrating-com/errors/callerrating-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/callerrating-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/callerrating-com/errors/callerrating-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callerrating-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/callerrating-com/conformance/callerrating-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callerrating-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/callerrating-com/overlays/callerrating-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/callerrating-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/callerrating-com/llms/callerrating-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callerrating-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/callerrating-com/llms/callerrating-com-developers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callerrating-com-developers-llms.txt
- group: other
  href: https://artifacts.apis.io/callerrating-com/a2a/callerrating-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/callerrating-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/callerrating-com/mcp/callerrating-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/callerrating-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/callerrating-com/mcp/callerrating-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callerrating-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/callerrating-com/well-known/callerrating-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/callerrating-com-security.txt
- group: agent
  href: https://artifacts.apis.io/callerrating-com/well-known/callerrating-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callerrating-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/callerrating-com/hosts/callerrating-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/callerrating-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/callerrating-com/vendors/callerrating-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/callerrating-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callerrating-com/security/callerrating-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callerrating-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callerrating-com/security/callerrating-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callerrating-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callerrating.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://callerrating.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://callerrating.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://callerrating.com/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://callerrating.readthedocs.io/en/latest/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://callerrating.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callerrating.com/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callerrating.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://callerrating.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/callerrating
- group: company
  title: ''
  type: About
  url: https://callerrating.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://callerrating.com/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://callerrating.com/privacy
created: '2026-12-23'
description: CallerRating is an international "who called me?" phone-number lookup and the hub of a family of local caller-reputation sites (Dialo.sk, Dialo.cz, Dialo.lv, Dialo.pt, Dialu.pl, Alodi.fr and others). For numbers in Slovakia, Czechia, the Baltics, Portugal, Spain, Greece, Finland, Poland, Romania, Hungary, Italy, Germany, France and Belgium it returns the number type, original carrier and area, the business a number belongs to, and user reviews with verdicts (safe, neutral, annoying, dangerous). It publishes a free, keyless, read-only public REST API with an OpenAPI 3.1 contract, a remote MCP server and an A2A agent.
image: https://callerrating.com/hub/logo-512.png
json_schemas:
- name: Feed
  property_count: 3
  slug: callerrating-com-feed
- name: Number
  property_count: 10
  slug: callerrating-com-number
- name: PlacePage
  property_count: 7
  slug: callerrating-com-place-page
- name: Place
  property_count: 5
  slug: callerrating-com-place
- name: Reviews
  property_count: 4
  slug: callerrating-com-reviews
jsonld:
- class_count: 9
  name: Callerrating Com Context
  property_count: 40
  slug: callerrating-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at callerrating.com; 6 tools listed.
  name: CallerRating MCP Server
  slug: callerrating-mcp-server
modified: '2026-12-23'
name: CallerRating
nav: Providers
network: true
overview: 'CallerRating publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The CallerRating catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CallerRating''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: CallerRating Plans Pricing
  plan_count: 3
  slug: callerrating-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: CallerRating Rate Limits
  slug: callerrating-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: CallerRating API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: callerrating-com-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    base: 52.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.06
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 33.3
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CallerRating Authentication
  slug: callerrating-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CallerRating Domain Security
  slug: callerrating-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: CallerRating Vulnerability Disclosure
  slug: callerrating-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: browse-area-or-carrier
  slug: callerrating-com-browse-area-or-carrier
  url: https://artifacts.apis.io/callerrating-com/skills/callerrating-com-browse-area-or-carrier.md
- name: spot-scam-wave
  slug: callerrating-com-spot-scam-wave
  url: https://artifacts.apis.io/callerrating-com/skills/callerrating-com-spot-scam-wave.md
- name: who-called-me
  slug: callerrating-com-who-called-me
  url: https://artifacts.apis.io/callerrating-com/skills/callerrating-com-who-called-me.md
slug: callerrating-com
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Telecommunications
- MCP
- A2A
- Open Data
website: https://callerrating.com/
---

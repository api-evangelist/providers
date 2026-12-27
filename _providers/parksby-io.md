---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Parksby Agentic Access
  operation_count: 3
  slug: parksby-io-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Anonymous remote MCP server (Streamable HTTP) with tools to search parking near a place, get one car park, and start a parking listing draft for an owner.
  name: Parksby MCP Server
  slug: parksby-mcp-server
- baseURL: https://api.parksby.io
  baseurl_source: declared
  description: The Occupancy API from Parksby, for occupancy.
  name: Parksby Occupancy API
  slug: parksby-io-occupancy-api
- baseURL: https://api.parksby.io
  baseurl_source: declared
  description: The Reservations API from Parksby, for reservations.
  name: Parksby Reservations API
  slug: parksby-io-reservations-api
- baseURL: https://api.parksby.io
  baseurl_source: declared
  description: The Search API from Parksby, for search.
  name: Parksby Search API
  slug: parksby-io-search-api
artifact_total: 15
asyncapis:
- description: ''
  name: Parksby Io Webhooks
  slug: parksby-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/parksby-io/agentic-access/parksby-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parksby-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/parksby-io/rate-limits/parksby-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parksby-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parksby-io/plans/parksby-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parksby-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parksby-io/rules/parksby-io-rules.yml
  title: ''
  type: Spectral
  url: rules/parksby-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/parksby-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parksby-io/asyncapi/parksby-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parksby-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/parksby-io/conventions/parksby-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parksby-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/parksby-io/sandbox/parksby-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/parksby-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/parksby-io/lifecycle/parksby-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parksby-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parksby-io/errors/parksby-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parksby-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parksby-io/conformance/parksby-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parksby-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parksby-io/llms/parksby-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parksby-io-llms.txt
- group: build
  href: https://artifacts.apis.io/parksby-io/mcp/parksby-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/parksby-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/parksby-io/hosts/parksby-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parksby-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/parksby-io/integrations/parksby-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parksby-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parksby-io/vendors/parksby-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parksby-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/parksby-io/authentication/parksby-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parksby-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://parksby.io/
- group: auth
  href: https://artifacts.apis.io/parksby-io/security/parksby-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parksby-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://parksby.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://parksby.io/developers
- group: company
  title: ''
  type: Blog
  url: https://parksby.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://parksby.io/media
- group: commercial
  title: ''
  type: Pricing
  url: https://parksby.io/plans
- group: operate
  title: ''
  type: Support
  url: https://parksby.io/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parksby.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parksby.io/terms-and-conditions
- group: company
  title: ''
  type: About
  url: https://parksby.io/about-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parksby
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parksby/
- group: start
  title: ''
  type: Login
  url: https://app.parksby.io
- group: start
  title: ''
  type: Portal
  url: https://spaces.parksby.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://parksby.io/privacy-policy
created: '2026-12-25'
description: Parksby (Parksby Technologies, founded in Nairobi, Kenya) is a parking app that helps drivers find car parks, garages, street parking and private spaces near where they are going, with prices, opening hours, EV chargers and live occupancy where an operator or driver reports it, in 20+ countries. Parking owners list spaces free in the app or the Spaces dashboard and can take reservations. For developers and AI agents Parksby publishes an OpenAPI 3.1 integration API (anonymous car park search, occupancy publishing with pbk_ keys, an HMAC-signed Reservations API and signed booking webhooks) and an anonymous remote MCP server at api.parksby.io/mcp.
image: https://parksby.io/opengraph-image?eb8ac2551afe4f6b
layout: provider
mcp_servers:
- description: Remote MCP server at api.parksby.io over streamable HTTP; 3 tools listed.
  name: Parksby MCP server
  slug: parksby
modified: '2026-12-25'
name: Parksby
nav: Providers
network: true
overview: 'Parksby publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Occupancy API, Reservations API, Search API, and 1 more. Tagged areas include Parking, Mobility, Transportation, Smart Cities, and EV Charging.


  The Parksby catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Parksby''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, support, developer portal, and 26 more developer resources.'
plans:
- name: Parksby Plans Pricing
  plan_count: 3
  slug: parksby-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Parksby Rate Limits
  slug: parksby-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Parksby API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: parksby-io-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 13.2
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.79
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Parksby Authentication
  slug: parksby-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Parksby Domain Security
  slug: parksby-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: find-parking
  slug: parksby-io-find-parking
  url: https://artifacts.apis.io/parksby-io/skills/parksby-io-find-parking.md
- name: manage-reservations
  slug: parksby-io-manage-reservations
  url: https://artifacts.apis.io/parksby-io/skills/parksby-io-manage-reservations.md
- name: publish-occupancy
  slug: parksby-io-publish-occupancy
  url: https://artifacts.apis.io/parksby-io/skills/parksby-io-publish-occupancy.md
slug: parksby-io
tags:
- Parking
- Mobility
- Transportation
- Smart Cities
- EV Charging
- Reservations
- Webhook
- MCP
- Kenya
website: https://parksby.io/
---

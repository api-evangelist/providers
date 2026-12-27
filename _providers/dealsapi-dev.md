---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Deals API Agentic Access
  operation_count: 7
  slug: dealsapi-dev-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- description: Remote, stateless streamable-HTTP MCP server exposing the deals_near, locate, send_feedback, describe_ontology and get_object tools, generated from the same registry as the HTTP API. Free, no key or a
  name: Deals API MCP Server
  slug: deals-api-mcp
- baseURL: https://api.dealsapi.dev
  baseurl_source: declared
  description: The Deals API from Deals API, for deals.
  name: Deals API Deals API
  slug: dealsapi-dev-deals-api
- baseURL: https://api.dealsapi.dev
  baseurl_source: declared
  description: The Object API from Deals API, for object.
  name: Deals API Object API
  slug: dealsapi-dev-object-api
- baseURL: https://api.dealsapi.dev
  baseurl_source: declared
  description: The Tools API from Deals API, for tools.
  name: Deals API Tools API
  slug: dealsapi-dev-tools-api
artifact_total: 13
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.dealsapi.dev</code
- group: agent
  href: https://artifacts.apis.io/dealsapi-dev/agentic-access/dealsapi-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dealsapi-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dealsapi-dev/rate-limits/dealsapi-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealsapi-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dealsapi-dev/plans/dealsapi-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealsapi-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dealsapi-dev/rules/dealsapi-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/dealsapi-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/dealsapi-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dealsapi-dev/conventions/dealsapi-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealsapi-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/dealsapi/deals-api/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/dealsapi-dev/security/dealsapi-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dealsapi-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dealsapi-dev/authentication/dealsapi-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dealsapi-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/dealsapi-dev/lifecycle/dealsapi-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dealsapi-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dealsapi-dev/errors/dealsapi-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dealsapi-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dealsapi-dev/conformance/dealsapi-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dealsapi-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dealsapi-dev/llms/dealsapi-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealsapi-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/dealsapi-dev/mcp/dealsapi-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dealsapi-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dealsapi-dev/well-known/dealsapi-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dealsapi-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/dealsapi-dev/hosts/dealsapi-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dealsapi-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/dealsapi-dev/integrations/dealsapi-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dealsapi-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dealsapi-dev/vendors/dealsapi-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dealsapi-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dealsapi-dev/security/dealsapi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealsapi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dealsapi.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://dealsapi.dev/guides
- group: docs
  title: ''
  type: APIReference
  url: https://dealsapi.dev/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dealsapi.dev/quickstart
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dealsapi.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dealsapi.dev/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dealsapi
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dealsapi/deals-api
- group: commercial
  title: ''
  type: Pricing
  url: https://dealsapi.dev/limits
- group: other
  title: ''
  type: APICatalog
  url: https://api.dealsapi.dev/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dealsapi.dev/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://dealsapi.dev/privacy
created: '2026-12-24'
description: Deals API is a free, keyless API and remote MCP server run by Creosote LLC that returns food and drink deals (lunch specials, daily specials, chain offers, happy hours) near any point in the United States. Each deal is ranked and carries when it is on, its conditions, a trust label and a source URL and quote from the venue's own page, with an explicit coverage status. Venue data comes from OpenStreetMap and Overture Maps; the server code is published under AGPL-3.0 on GitHub.
image: https://dealsapi.dev/icon-512.png
layout: provider
mcp_servers:
- description: ''
  name: Deals API MCP Server
  slug: mcp
modified: '2026-12-24'
name: Deals API
nav: Providers
network: true
overview: 'Deals API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Deals API, Object API, Tools API, and 1 more. Tagged areas include Company, Food, Restaurant, Deals, and Local Search.


  The Deals API catalog on APIs.io includes 1 Spectral governance ruleset.


  Deals API''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 27 more developer resources.'
plans:
- name: Deals API Plans Pricing
  plan_count: 1
  slug: dealsapi-dev-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: Deals API Rate Limits
  slug: dealsapi-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Deals API API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 2
  slug: dealsapi-dev-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 42.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Deals API Authentication
  slug: dealsapi-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Deals API Domain Security
  slug: dealsapi-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deals API Vulnerability Disclosure
  slug: dealsapi-dev-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: find-deals-near-a-place
  slug: dealsapi-dev-find-deals-near-a-place
  url: https://artifacts.apis.io/dealsapi-dev/skills/dealsapi-dev-find-deals-near-a-place.md
slug: dealsapi-dev
tags:
- Company
- Food
- Restaurant
- Deals
- Local Search
- Geolocation
- MCP
- AI Agents
- Open Source
website: https://dealsapi.dev/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.wayline.com
  baseurl_source: declared
  description: 'The Wayline API (WAPI) lets your systems, and AI agents acting for you, read and manage your Wayline organization: rental listings, contacts, their tours and conversations, leads and the knowledge bas'
  name: Wayline API
  slug: wayline-api
- description: The same Wayline API served as an MCP server for AI assistants, one tool per endpoint, at https://mcp.wayline.com. People connect by signing in with their Wayline account (OAuth with PKCE, authorizati
  name: Wayline MCP Server
  slug: wayline-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/wayline/rate-limits/wayline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wayline-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wayline/rules/wayline-rules.yml
  title: ''
  type: Spectral
  url: rules/wayline-rules.yml
- group: design
  href: https://artifacts.apis.io/wayline/vocabulary/wayline-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wayline-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wayline/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wayline/conventions/wayline-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wayline-conventions.yml
- group: design
  href: https://artifacts.apis.io/wayline/conventions/wayline-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wayline-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wayline/authentication/wayline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wayline-authentication.yml
- group: design
  href: https://artifacts.apis.io/wayline/lifecycle/wayline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wayline-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wayline/errors/wayline-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wayline-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wayline/conformance/wayline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wayline-conformance.yml
- group: other
  href: https://artifacts.apis.io/wayline/overlays/wayline-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wayline-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wayline/llms/wayline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wayline-llms.txt
- group: build
  href: https://artifacts.apis.io/wayline/mcp/wayline-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wayline-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wayline/mcp/wayline-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wayline-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wayline/well-known/wayline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wayline-well-known.yml
- group: other
  href: https://artifacts.apis.io/wayline/hosts/wayline-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wayline-hosts.yml
- group: build
  href: https://artifacts.apis.io/wayline/integrations/wayline-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wayline-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wayline/vendors/wayline-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wayline-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wayline.com`;
- group: auth
  href: https://artifacts.apis.io/wayline/security/wayline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wayline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wayline.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wayline.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wayline.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wayline.com/index.md
- group: company
  title: ''
  type: Blog
  url: https://www.wayline.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.wayline.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wayline.com/terms-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wayline.com/terms-privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.wayline.com/contact
- group: company
  title: ''
  type: About
  url: https://www.wayline.com/about
- group: build
  title: ''
  type: Integrations
  url: https://www.wayline.com/integrations
- group: company
  title: ''
  type: Careers
  url: https://www.wayline.com/careers
- group: agent
  title: ''
  type: LlmsTxt
  url: https://docs.wayline.com/llms.txt
created: '2026-12-24'
description: 'Wayline is a San Francisco-based, Y Combinator-backed company that runs a 24/7 AI front desk for multifamily property operators: AI plus a human team answer every call and lead, book tours, triage after-hours issues and coordinate maintenance work orders from inquiry to signed lease or resolution. Its Wayline API (WAPI) is served as REST and as an MCP server with one API key, letting systems and AI agents manage listings, contacts, tours, conversations, leads and the knowledge base Wayline agents answer from.'
image: https://www.wayline.com/brand/logo/wayline-avatar.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.wayline.com requiring OAuth; 32 tools listed.
  name: Wayline MCP Server
  slug: wayline-mcp-server
modified: '2026-12-24'
name: Wayline
nav: Providers
network: true
overview: 'Wayline is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, Multifamily, Real Estate, and Artificial Intelligence.


  The Wayline catalog on APIs.io includes 1 Spectral governance ruleset.


  Wayline''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 28 more developer resources.'
plans:
- name: Wayline Plans Pricing
  plan_count: 0
  slug: wayline-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Wayline Rate Limits
  slug: wayline-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Wayline API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: wayline-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 34.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.48
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 13.5
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wayline Authentication
  slug: wayline-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Wayline Domain Security
  slug: wayline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: wayline-review-pending-knowledge
  slug: wayline-review-pending-knowledge
  url: https://artifacts.apis.io/wayline/skills/wayline-review-pending-knowledge.md
slug: wayline
tags:
- Company
- Property Management
- Multifamily
- Real Estate
- Artificial Intelligence
- Leasing
- Maintenance
- Call Center
- MCP
website: https://www.wayline.com/
---

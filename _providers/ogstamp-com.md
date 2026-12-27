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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ogstamp-com Agentic Access
  operation_count: 8
  slug: ogstamp-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://ogstamp.com
  baseurl_source: declared
  description: The Auto API from ogstamp-com — 1 operation(s) for auto.
  name: ogstamp-com Auto API
  slug: ogstamp-com-auto-api
- baseURL: https://ogstamp.com
  baseurl_source: declared
  description: The Credits API from ogstamp-com — 1 operation(s) for credits.
  name: ogstamp-com Credits API
  slug: ogstamp-com-credits-api
- baseURL: https://ogstamp.com
  baseurl_source: declared
  description: The Mcp API from ogstamp-com — 1 operation(s) for mcp.
  name: ogstamp-com MCP API
  slug: ogstamp-com-mcp-api
- baseURL: https://ogstamp.com
  baseurl_source: declared
  description: The Og API from ogstamp-com — 1 operation(s) for og.
  name: ogstamp-com Og API
  slug: ogstamp-com-og-api
- baseURL: https://ogstamp.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Packs API from ogstamp-com — 1 operation(s) for packs.
  name: ogstamp-com Packs API
  slug: ogstamp-com-packs-api
- baseURL: https://ogstamp.com
  baseurl_source: declared
  description: The Peek API from ogstamp-com — 1 operation(s) for peek.
  name: ogstamp-com Peek API
  slug: ogstamp-com-peek-api
- baseURL: https://ogstamp.com
  baseurl_source: declared
  description: The Recover API from ogstamp-com — 1 operation(s) for recover.
  name: ogstamp-com Recover API
  slug: ogstamp-com-recover-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/ogstamp-com/capabilities/ogstamp-com-capability-edges.yml
  title: ogstamp-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ogstamp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ogstamp-com/agentic-access/ogstamp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ogstamp-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ogstamp-com/rate-limits/ogstamp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ogstamp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ogstamp-com/plans/ogstamp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ogstamp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ogstamp-com/rules/ogstamp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ogstamp-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/ogstamp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ogstamp-com/authentication/ogstamp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ogstamp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ogstamp-com/errors/ogstamp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ogstamp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ogstamp-com/conformance/ogstamp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ogstamp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ogstamp-com/llms/ogstamp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ogstamp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/ogstamp-com/mcp/ogstamp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ogstamp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ogstamp-com/mcp/ogstamp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ogstamp-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ogstamp-com/hosts/ogstamp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ogstamp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ogstamp-com/vendors/ogstamp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ogstamp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ogstamp-com/security/ogstamp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ogstamp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ogstamp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ogstamp.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://ogstamp.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ogstamp.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ogstamp.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/ogstamp-com/terms/ogstamp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ogstamp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ogstamp-com/privacy/ogstamp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ogstamp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ogstamp-com/eligibility/ogstamp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ogstamp-com-eligibility.yml
created: '2026-10-31'
description: OG Stamp provides a pay‑as‑you‑go API for generating Open Graph and social card images. Users can create custom images via a simple HTTP endpoint, purchase credit packs through PayPal, and integrate the service with client libraries for Node/TypeScript. No subscription required. The platform offers themes, automatic URL parsing for titles and descriptions, and a free designer for quick previews, making it suitable for developers and marketers seeking dynamic visual content without managing image assets.
image: https://ogstamp.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at ogstamp.com.
  name: ogstamp-com MCP Server
  slug: ogstamp-com-mcp-yml
modified: '2026-10-31'
name: ogstamp-com
nav: Providers
network: true
overview: 'ogstamp-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auto API, Credits API, MCP API, and 4 more. Tagged areas include Open Graph, Image Generation, Pay-as-you-go, and Social Media.


  The ogstamp-com catalog on APIs.io includes 1 Spectral governance ruleset.


  ogstamp-com''s developer surface includes authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: ogstamp-com Plans Pricing
  plan_count: 3
  slug: ogstamp-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: ogstamp-com Rate Limits
  slug: ogstamp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: ogstamp-com API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: ogstamp-com-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.78
  coverage:
    artifact_dirs: 29
    catalog_earned: 56.5
    catalog_earned_first_party: 20.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 52.4
    developer_ergonomics: 27.2
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ogstamp-com/ogstamp-com-2026-11-03T140459.png
security:
- kind: authentication
  name: ogstamp-com Authentication
  slug: ogstamp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ogstamp-com Domain Security
  slug: ogstamp-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: render-og-image
  slug: ogstamp-com-render-og-image
  url: https://artifacts.apis.io/ogstamp-com/skills/ogstamp-com-render-og-image.md
slug: ogstamp-com
tags:
- Open Graph
- Image Generation
- Pay-as-you-go
- Social Media
website: https://ogstamp.com/
---

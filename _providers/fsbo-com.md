---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fsbo-com/llms/fsbo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fsbo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fsbo-com/mcp/fsbo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fsbo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fsbo-com/well-known/fsbo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fsbo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fsbo-com/hosts/fsbo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fsbo-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://fsbo.com/press
- group: auth
  href: https://artifacts.apis.io/fsbo-com/security/fsbo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fsbo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fsbo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fsbo.com/learn
- group: operate
  title: ''
  type: Support
  url: https://fsbo.com/help
- group: company
  title: ''
  type: Blog
  url: https://fsbo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fsbo.com/packages
- group: start
  title: ''
  type: SignUp
  url: https://fsbo.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fsbo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fsbo.com/privacy
- group: commercial
  href: https://artifacts.apis.io/fsbo-com/terms/fsbo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fsbo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fsbo-com/privacy/fsbo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fsbo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fsbo-com/eligibility/fsbo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fsbo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fsbo-com/ai-preferences/fsbo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fsbo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fsbo-com/data-license/fsbo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fsbo-com-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: All attempted OpenAPI spec URLs on fsbo.com, support.fsbo.com, and api.fsbo.com returned 404 or 403, and no documentation host was identified.
  evidence:
  - status: 404
    url: https://fsbo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: FSBO.com is a technology platform that enables homeowners to sell their homes directly without a real‑estate agent. The service provides free listings, optional paid plans with premium tools, MLS syndication, and support resources such as a Learning Center, blog, and FAQ. By eliminating commissions, FSBO.com helps sellers keep more equity while offering step‑by‑step guidance, pricing calculators, and legal paperwork assistance across all 50 U.S. states.
image: https://fsbo.com/images/fsbo-gold-black.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.fsbo.com.
  name: FSBO.com MCP Server
  slug: fsbo-com-mcp-yml
modified: '2026-10-28'
name: FSBO.com
nav: Providers
network: true
overview: 'FSBO.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Marketplace, Software-as-a-Service, Home Selling, and FSBO.


  FSBO.com''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 14 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.66
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fsbo-com/fsbo-com-2026-11-03T132352.png
security:
- kind: domain-security
  name: FSBO.com Domain Security
  slug: fsbo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fsbo-com
tags:
- Real Estate
- Marketplace
- Software-as-a-Service
- Home Selling
- FSBO
website: https://fsbo.com/
---

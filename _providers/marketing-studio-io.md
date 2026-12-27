---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/marketing-studio-io/plans/marketing-studio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketing-studio-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/marketing-studio-io/llms/marketing-studio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketing-studio-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketing-studio-io/mcp/marketing-studio-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marketing-studio-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marketing-studio-io/well-known/marketing-studio-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketing-studio-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketing-studio-io/hosts/marketing-studio-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marketing-studio-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketing-studio-io/vendors/marketing-studio-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/marketing-studio-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketing-studio.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://marketing-studio.io/support
- group: start
  title: ''
  type: SignUp
  url: https://marketing-studio.io/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketing-studio.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://marketing-studio.io/pricing
- group: auth
  href: https://artifacts.apis.io/marketing-studio-io/security/marketing-studio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketing-studio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketing-studio.io
- group: docs
  title: ''
  type: Documentation
  url: https://marketing-studio.io/llms.txt
coverage:
  checked: '2026-12-23'
  detail: OpenAPI spec not found at https://marketing-studio.io/openapi.json (404)
  evidence:
  - status: 404
    url: https://marketing-studio.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: AI Marketing Studio provides a platform for small businesses to create brand kits, generate marketing assets, and launch campaigns across posts, ads, email, hero images, and banners. Users receive 150 free credits to experiment with the service, which supports multiple languages and offers tools for brand consistency and rapid content creation.
image: https://marketing-studio.io/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at marketing-studio.io requiring OAuth.
  name: AI Marketing Studio MCP Server
  slug: marketing-studio-io-mcp-yml
modified: '2026-12-23'
name: AI Marketing Studio
nav: Providers
network: true
overview: 'AI Marketing Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Artificial Intelligence, Branding, and Campaigns.


  AI Marketing Studio''s developer surface includes support, signup flow, pricing, documentation, and 10 more developer resources.'
plans:
- name: AI Marketing Studio Plans Pricing
  plan_count: 4
  slug: marketing-studio-io-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AI Marketing Studio Domain Security
  slug: marketing-studio-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marketing-studio-io
tags:
- Company
- Marketing
- Artificial Intelligence
- Branding
- Campaigns
website: https://marketing-studio.io
---

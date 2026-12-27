---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MarginGlow provides a platform for managing margins and financial workflows.
  name: MarginGlow API
  slug: marginglow-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/marginglow-com/plans/marginglow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marginglow-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/marginglow-com/mcp/marginglow-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marginglow-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/marginglow-com/hosts/marginglow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marginglow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/marginglow-com/vendors/marginglow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marginglow-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marginglow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marginglow.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marginglow.com/pricing
- group: auth
  href: https://artifacts.apis.io/marginglow-com/security/marginglow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marginglow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marginglow.com/
created: '2026-11-17'
description: MarginGlow is an AI‑powered growth assistant for small‑business owners, helping them attract more customers, reduce costs and improve margins. Built by Tao Climate Limited in Dublin, it offers a free Business Check‑up, AI‑driven insights, and a Pro subscription for deeper analysis. The platform leverages Google Gemini on Google Cloud and emphasizes privacy, with data staying secure and not shared externally.
image: https://www.marginglow.com/social-speed-v1/marginglow-social-card.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.marginglow.com.
  name: MarginGlow MCP Server
  slug: marginglow-com-mcp-yml
modified: '2026-11-17'
name: MarginGlow
nav: Providers
network: true
overview: 'MarginGlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Small Business, Google Business Profile, and Sustainability.


  MarginGlow''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: MarginGlow Plans Pricing
  plan_count: 2
  slug: marginglow-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marginglow-com/marginglow-com-2026-12-08T230108.png
security:
- kind: domain-security
  name: MarginGlow Domain Security
  slug: marginglow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marginglow-com
tags:
- Artificial Intelligence
- Marketing
- Small Business
- Google Business Profile
- Sustainability
website: https://marginglow.com/
---

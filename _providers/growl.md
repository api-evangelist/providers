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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Growl provides media and talent services; API details are not publicly available.
  name: Growl API
  slug: growl-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/growl/llms/growl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growl-llms.txt
- group: other
  href: https://artifacts.apis.io/growl/hosts/growl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growl-hosts.yml
- group: other
  href: https://artifacts.apis.io/growl/vendors/growl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growl-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growl.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/growl/security/growl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growl.com/
coverage:
  checked: '2026-12-03'
  detail: Request access page requires contacting sales, no public API documentation or spec is available.
  evidence:
  - status: 200
    url: https://portal.growl.com/request-access
  reason: sales-gate
  state: gated
created: '2026-12-02'
description: Growl is a media company that operates a portfolio of 194 owned channels and runs a talent agency that helps creators and brands grow across social platforms. It provides services in content creation, distribution, and brand partnership management, leveraging a network of influencers and digital media assets to reach audiences worldwide.
image: https://growl.com/og-g.jpg
layout: provider
modified: '2026-12-02'
name: Growl
nav: Providers
network: true
overview: Growl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Influencer, Talent Agency, Content Creation, and Branding.
random_paper: 35
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growl/growl-2026-12-08T213434.png
security:
- kind: domain-security
  name: Growl Domain Security
  slug: growl-domain-security
  summary_line: TLSv1.3
slug: growl
tags:
- Media
- Influencer
- Talent Agency
- Content Creation
- Branding
- Company
website: https://growl.com/
---

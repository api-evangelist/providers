---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server behind the Workweek "AI connector" (homepage: "Run it from Claude. Draft, schedule and check results from your own AI tools"), for creators publishing in the Workweek communities. Th'
  name: Workweek AI Connector (MCP)
  slug: workweek-ai-connector
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/workweek/rate-limits/workweek-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workweek-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/workweek/authentication/workweek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workweek-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workweek/scopes/workweek-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workweek-scopes.yml
- group: design
  href: https://artifacts.apis.io/workweek/lifecycle/workweek-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workweek-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workweek/conformance/workweek-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workweek-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workweek/llms/workweek-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workweek-llms.txt
- group: agent
  href: https://artifacts.apis.io/workweek/well-known/workweek-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workweek-well-known.yml
- group: other
  href: https://artifacts.apis.io/workweek/hosts/workweek-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workweek-hosts.yml
- group: other
  href: https://artifacts.apis.io/workweek/vendors/workweek-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workweek-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workweek.com/
- group: auth
  href: https://artifacts.apis.io/workweek/security/workweek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workweek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workweek.com/
- group: company
  title: ''
  type: About
  url: https://workweek.com/about/
- group: other
  title: ''
  type: Advertising
  url: https://advertising.workweek.com/
- group: company
  title: ''
  type: Careers
  url: https://workweek.com/join-our-team/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workweek.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workweek.com/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/workweekinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workweek-media/
created: '2026-12-25'
description: 'Workweek (Workweek Media Inc., a Delaware corporation) is a B2B media company and content platform for practitioner creators: working professionals who write newsletters, host podcasts and video, run virtual and live events, and build communities for peers in their own industry. Its networks cover people and HR (Safe Space), healthcare (HIHpoint), banking and fintech (Finity), marketing (Marketingland) and ecommerce. Workweek sells advertising into creator newsletters through its B2B ad network and offers a free publishing platform with a community app, creator sites and an AI connector. Surfaced via the API Evangelist harvest backlog (secondary-market listing).'
image: https://workweek.com/wp-content/uploads/2021/11/workweek-black.png
layout: provider
modified: '2026-12-25'
name: Workweek
nav: Providers
network: true
overview: 'Workweek is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Newsletters, Podcasts, and Creator Economy.


  Workweek''s developer surface includes authentication and 18 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 1
  name: Workweek Rate Limits
  slug: workweek-rate-limits
scopes:
- name: Workweek Scopes
  scope_count: 16
  slug: workweek-scopes
  summary_line: 16 scopes
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 21.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.69
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Workweek Authentication
  slug: workweek-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Workweek Domain Security
  slug: workweek-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workweek
tags:
- Company
- Media
- Newsletters
- Podcasts
- Creator Economy
- B2B Advertising
- Professional Communities
website: https://workweek.com/
---

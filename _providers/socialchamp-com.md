---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Social Champ platform
  name: Social Champ API
  slug: social-champ-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/socialchamp-com/rate-limits/socialchamp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/socialchamp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/socialchamp-com/plans/socialchamp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialchamp-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/socialchamp-com/security/socialchamp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/socialchamp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialchamp-com/authentication/socialchamp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialchamp-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/socialchamp-com/llms/socialchamp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialchamp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/socialchamp-com/well-known/socialchamp-com-socialchamp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socialchamp-com-socialchamp-security.txt
- group: auth
  href: https://artifacts.apis.io/socialchamp-com/well-known/socialchamp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socialchamp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/socialchamp-com/well-known/socialchamp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialchamp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialchamp-com/hosts/socialchamp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialchamp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialchamp-com/vendors/socialchamp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialchamp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.socialchamp.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.socialchamp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.socialchamp.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.socialchamp.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.socialchamp.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.socialchamp.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.socialchamp.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.socialchamp.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.socialchamp.com/
- group: auth
  href: https://artifacts.apis.io/socialchamp-com/security/socialchamp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socialchamp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialchamp-com/security/socialchamp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialchamp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.socialchamp.com/
coverage:
  checked: '2026-11-25'
  detail: Developer API reference page is a JavaScript‑rendered site with no downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developers.socialchamp.com/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Social Champ is an AI‑native social media management platform designed for agencies, creators and brands. It centralises strategy, content creation, scheduling and analytics across 12+ platforms, offering multi‑step approvals, white‑labeling and granular permissions. The tool emphasizes intelligent automation, fair pricing and fast onboarding, serving over 150,000 users in 100+ countries.
image: https://www.socialchamp.com/wp-content/uploads/2026/01/Social-Champ-Banner.png
layout: provider
modified: '2026-11-24'
name: Social Champ
nav: Providers
network: true
overview: 'Social Champ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Software-as-a-Service, Artificial Intelligence, Marketing, and Agency Tools.


  Social Champ''s developer surface includes authentication, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Social Champ Plans Pricing
  plan_count: 7
  slug: socialchamp-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Social Champ Rate Limits
  slug: socialchamp-com-rate-limits
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 33.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.43
  coverage:
    artifact_dirs: 13
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Social Champ Authentication
  slug: socialchamp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Social Champ Domain Security
  slug: socialchamp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Social Champ Vulnerability Disclosure
  slug: socialchamp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: socialchamp-com
tags:
- Social Media
- Software-as-a-Service
- Artificial Intelligence
- Marketing
- Agency Tools
website: https://www.socialchamp.com/
---

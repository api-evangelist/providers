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
- description: WeLink Developer Portal at developer.welink.com, whose only public page reads "Sign in to access API documentation and platform resources." Sign-in is through an Amazon Cognito user pool (welink-dev-p
  name: WeLink Developer Portal
  slug: welink-developer-portal
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/welink/plans/welink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/welink-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/welink/llms/welink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/welink-llms.txt
- group: other
  href: https://artifacts.apis.io/welink/hosts/welink-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/welink-hosts.yml
- group: other
  href: https://artifacts.apis.io/welink/vendors/welink-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/welink-vendors.yml
- group: auth
  href: https://artifacts.apis.io/welink/security/welink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.welink.com/
- group: company
  title: ''
  type: About
  url: https://www.welink.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.welink.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.welink.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://signup.welink.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.welink.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.welink.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.welink.com/careers
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.welink.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wearewelink
- group: other
  title: ''
  type: Listing
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-25'
  detail: developer.welink.com is titled "WeLink Developer Portal" and says "Sign in to access API documentation and platform resources", offering only an Amazon Cognito sign-in (WeLink Google Workspace or email), so no API reference, base URL or contract is publicly readable; api.welink.com did not answer and no OpenAPI, AsyncAPI, GraphQL, MCP or GitHub-hosted contract was found on any WeLink host.
  evidence:
  - status: 200
    url: https://developer.welink.com/
  - status: 403
    url: https://developer.welink.com/mcp
  - status: 200
    url: https://www.welink.com/
  - status: 200
    url: https://help.welink.com/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'WeLink (WeLink Communications, Inc.) is a U.S. internet service provider delivering "wireless fiber": gigabit-class fixed wireless internet with symmetrical upload and download speeds and unlimited data for homes and small businesses. It connects to nearby fiber, beams the signal from existing towers to Network Homes that repeat it across neighborhoods, and installs a small rooftop radio plus a mesh Wi-Fi router, serving markets including Las Vegas, Phoenix, Dallas, Los Angeles and Schuylkill Haven, Pennsylvania. Surfaced via the API Evangelist harvest backlog (source: secondary-market); the company publishes no public developer API.'
image: https://cdn.prod.website-files.com/68767b50c9782c37ad9c3b2c/68772fe8c2d071288364e711_Logo.svg
layout: provider
modified: '2026-12-25'
name: WeLink
nav: Providers
network: true
overview: 'WeLink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internet Service Provider, Fixed Wireless, Broadband, and Telecommunications.


  WeLink''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: WeLink Plans Pricing
  plan_count: 3
  slug: welink-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 20.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WeLink Domain Security
  slug: welink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: welink
tags:
- Company
- Internet Service Provider
- Fixed Wireless
- Broadband
- Telecommunications
- Wireless Fiber
website: https://www.welink.com/
---

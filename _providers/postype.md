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
    consent_identity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.postype.com/
- group: other
  href: https://artifacts.apis.io/postype/hosts/postype-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postype-hosts.yml
- group: other
  href: https://artifacts.apis.io/postype/vendors/postype-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postype-vendors.yml
- group: auth
  href: https://artifacts.apis.io/postype/security/postype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postype-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.postype.com/
- group: operate
  title: ''
  type: Support
  url: https://help.postype.com/hc/ko
- group: company
  title: ''
  type: Blog
  url: https://www.postype.com/@blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postype
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.postype.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.postype.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.postype.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.postype.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/postypeteam
- group: company
  title: ''
  type: X-About
  url: https://about.postype.com/
coverage:
  checked: '2026-12-24'
  detail: Postype documents no developer API, portal or contract on www.postype.com, about.postype.com or its Zendesk help center (www.postype.com/developers 404s, github.com/postype has 0 public repos); api.postype.com exists only as the undocumented 401 backend of its own apps.
  evidence:
  - status: 200
    url: https://www.postype.com/
  - status: 404
    url: https://www.postype.com/developers
  - status: 200
    url: https://help.postype.com/hc/ko
  - status: 200
    url: https://api.github.com/orgs/postype/repos
  - status: 401
    url: https://api.postype.com/
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Postype (포스타입; legal entity Postype, Inc. / 주식회사 포스타입, Seoul, South Korea) operates a creative community platform where creators publish and sell posts, webtoons, novels and other content to fans, with paid posts, memberships, requests, sponsorships, Character Talk and open channels delivered through its web and mobile apps. The site is available in many languages and is backed by a multilingual help center and a rights-infringement reporting center. No public developer API or developer portal was found on its own sites.
image: https://image.ninehire.com/brand/67d06c60-0549-11f1-bd8c-7fc78685a15a/e2575680-3eea-11f1-89d9-cb559ed759c0.png
layout: provider
modified: '2026-12-24'
name: Postype
nav: Providers
network: true
overview: 'Postype is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Content Publishing, Webtoons, and Fan Community.


  Postype''s developer surface includes documentation, support, engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: Postype Plans Pricing
  plan_count: 0
  slug: postype-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Postype Rate Limits
  slug: postype-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.7
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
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
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Postype Domain Security
  slug: postype-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postype
tags:
- Company
- Creator Economy
- Content Publishing
- Webtoons
- Fan Community
- South Korea
- Digital Content Marketplace
website: https://www.postype.com/
---

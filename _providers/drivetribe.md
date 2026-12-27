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
- group: other
  href: https://artifacts.apis.io/drivetribe/hosts/drivetribe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drivetribe-hosts.yml
- group: build
  href: https://artifacts.apis.io/drivetribe/packages/drivetribe-packages.yml
  title: ''
  type: SDKs
  url: packages/drivetribe-packages.yml
- group: build
  href: https://artifacts.apis.io/drivetribe/packages/drivetribe-packages.yml
  title: ''
  type: Packages
  url: packages/drivetribe-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://drivetribe.com/register-interest/
- group: auth
  href: https://artifacts.apis.io/drivetribe/security/drivetribe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drivetribe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drivetribe.com/
- group: company
  title: ''
  type: Blog
  url: https://drivetribe.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://drivetribe.com/about/
- group: operate
  title: ''
  type: Support
  url: https://drivetribe.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drivetribe.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drivetribe.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drivetribe
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/drivetribe/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Drivetribe
- group: company
  title: ''
  type: Twitter
  url: https://x.com/DRIVETRIBE
created: '2026-12-15'
description: DriveTribe (operated by DT Digital Limited, registered in England and Wales, number 13789739) is a London-based automotive media company that describes itself as the home of high-end motoring content. It started out as a platform for a global community of car enthusiasts, founded by Jeremy Clarkson, Richard Hammond and James May, and today produces automotive video content and offers automotive marketing services (bespoke content, integrations and social campaigns) for brands across its YouTube and social channels. No public developer API, developer portal or API documentation is published on drivetribe.com. Backed by Atomico.
image: https://drivetribe.com/wp-content/uploads/2023/08/fav2.png
layout: provider
modified: '2026-12-15'
name: DriveTribe
nav: Providers
network: true
overview: 'DriveTribe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Media, Video Production, and Marketing.


  DriveTribe''s developer surface includes signup flow, engineering blog, support, YouTube channel, and 11 more developer resources.'
plans:
- name: DriveTribe Plans Pricing
  plan_count: 0
  slug: drivetribe-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: DriveTribe Rate Limits
  slug: drivetribe-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 13.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.5
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DriveTribe Domain Security
  slug: drivetribe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: drivetribe
tags:
- Company
- Automotive
- Media
- Video Production
- Marketing
- Content
- Community
website: https://drivetribe.com/
---

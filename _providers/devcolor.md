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
- group: commercial
  href: https://artifacts.apis.io/devcolor/plans/devcolor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devcolor-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/devcolor/hosts/devcolor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/devcolor-hosts.yml
- group: other
  href: https://artifacts.apis.io/devcolor/vendors/devcolor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/devcolor-vendors.yml
- group: build
  href: https://artifacts.apis.io/devcolor/packages/devcolor-packages.yml
  title: ''
  type: SDKs
  url: packages/devcolor-packages.yml
- group: build
  href: https://artifacts.apis.io/devcolor/packages/devcolor-packages.yml
  title: ''
  type: Packages
  url: packages/devcolor-packages.yml
- group: auth
  href: https://artifacts.apis.io/devcolor/security/devcolor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devcolor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devcolor.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.devcolor.org/
- group: operate
  title: ''
  type: Support
  url: https://devcolor.org/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devcolor.org/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://devcolor.org/membership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/devcolor
created: '2026-12-15'
description: DevColor (styled /dev/color) is a nonprofit global career accelerator for Black software engineers, technologists and executives, founded in 2015. It runs A* (A Star), a peer mentorship program for software engineers organized in squads, offers professional, entrepreneur and supporter memberships, hosts events such as The Power of Us Summit, and partners with companies as an accountability partner on investing in, employing and being led by Black technologists. It publishes no public API.
image: https://devcolor.org/wp-content/uploads/2021/05/cropped-Logo-white.png
layout: provider
modified: '2026-12-15'
name: DevColor
nav: Providers
network: true
overview: 'DevColor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Diversity, Career Development, and Mentorship.


  DevColor''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
plans:
- name: DevColor Plans Pricing
  plan_count: 2
  slug: devcolor-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: DevColor Rate Limits
  slug: devcolor-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 15.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.1
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DevColor Domain Security
  slug: devcolor-domain-security
  summary_line: TLSv1.3 · HSTS
slug: devcolor
tags:
- Company
- Non-Profit
- Diversity
- Career Development
- Mentorship
- Software Engineering
- Community
website: https://devcolor.org/
---

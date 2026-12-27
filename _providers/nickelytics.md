---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The authentication, session, organization and admin API behind the Nickelytics / R-Ads Ad Manager. It is a Better Auth instance whose auto-generated OpenAPI 3.1.1 document is served publicly at /api/a
  name: Nickelytics R-Ads Platform Authentication API
  slug: nickelytics-r-ads-platform-authentication-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/nickelytics/lifecycle/nickelytics-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nickelytics-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/nickelytics/hosts/nickelytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nickelytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/nickelytics/vendors/nickelytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nickelytics-vendors.yml
- group: other
  title: Kiwibot
  type: ParentCompany
  url: https://apis.io/providers/kiwibot/
- group: company
  title: ''
  type: Website
  url: https://nickelytics.com/
- group: operate
  title: ''
  type: Support
  url: https://www.robot.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.robot.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.robot.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://admanager.robot.com/
- group: company
  title: ''
  type: Blog
  url: https://robots.nickelytics.com/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nickelytics
- group: auth
  href: https://artifacts.apis.io/nickelytics/security/nickelytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nickelytics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nickelytics/well-known/nickelytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nickelytics-well-known.yml
- group: design
  href: https://artifacts.apis.io/nickelytics/conformance/nickelytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nickelytics-conformance.yml
- group: design
  href: https://artifacts.apis.io/nickelytics/lifecycle/nickelytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nickelytics-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/nickelytics/packages/nickelytics-packages.yml
  title: ''
  type: Packages
  url: packages/nickelytics-packages.yml
- group: commercial
  href: https://artifacts.apis.io/nickelytics/plans/nickelytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nickelytics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nickelytics/rate-limits/nickelytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nickelytics-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/nickelytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Nickelytics is a data-driven out-of-home (OOH) and digital-out-of-home (DOOH) advertising platform that turns moving assets into measurable media. It wraps gig-economy and rideshare vehicles, autonomous sidewalk delivery robots, and e-scooters with brand campaigns, then layers geo-targeting, programmatic DOOH buying, route verification, proof-of-play, and performance reporting into a single campaign dashboard. Nickelytics was acquired by Kiwibot for roughly $25M in September 2024; Kiwibot rebranded to Robot.com in 2025 and Nickelytics now ships as the "R-Ads" advertising product, a self-serve suite covering robot media (RDOOH), vehicle wraps (MOOH) and digital screens (DOOH), bought through the R-Ads Ad Manager at admanager.robot.com. Nickelytics publishes no developer portal, API reference or SDKs. The only machine-readable contract it serves is the platform authentication API — a Better Auth instance whose OpenAPI 3.1.1 document is public at api.nickelytics.com and api-ads.robot.com
  — while the campaign/reporting surface behind /v1 is authenticated and undocumented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nickelytics.png
layout: provider
modified: '2026-08-12'
name: Nickelytics
nav: Providers
network: true
overview: 'Nickelytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Out-of-Home, Digital Out Of Home, and Programmatic Advertising.


  Nickelytics'' developer surface includes support, signup flow, engineering blog, and 16 more developer resources.'
plans:
- name: Nickelytics Plans Pricing
  plan_count: 0
  slug: nickelytics-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Nickelytics Rate Limits
  slug: nickelytics-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 16.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 17.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nickelytics/nickelytics-2026-08-07T185252.png
security:
- kind: authentication
  name: Nickelytics Authentication
  slug: nickelytics-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Nickelytics Domain Security
  slug: nickelytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Authenticate to the R-Ads platform and scope a session to an advertiser
  slug: nickelytics-authenticate-and-scope-session
  url: https://artifacts.apis.io/nickelytics/skills/nickelytics-authenticate-and-scope-session.md
- name: Manage an R-Ads advertiser organization and its members
  slug: nickelytics-manage-advertiser-organization
  url: https://artifacts.apis.io/nickelytics/skills/nickelytics-manage-advertiser-organization.md
slug: nickelytics
tags:
- Company
- Advertising
- Out-of-Home
- Digital Out Of Home
- Programmatic Advertising
- Mobility
- Robotics
- Rideshare
- AdTech
- Authentication
website: https://nickelytics.com/
---

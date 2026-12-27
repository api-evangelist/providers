---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    error_semantics: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The zSpace Core SDK is a native C API (documented as native_sdk_4.0) that lets an application drive a zSpace display: it loads the SDK runtime, detects connected peripherals, and exposes fourteen API '
  name: zSpace Core SDK (Native C API)
  slug: zspace-core-sdk
- description: The web API behind the zSpace developer portal and account surface, served from api.zspace.com/v2 and named as apiUrlV2 in the portal's own published runtime configuration. It is a Node/NestJS service
  name: zSpace Developer Portal API (v2)
  slug: zspace-developer-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://zspace.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zspace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zspace.com/assets/sdk-manual/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.zspace.com/assets/sdk-manual/modules.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zspace
- group: company
  title: ''
  type: Blog
  url: https://blog.zspace.com/
- group: operate
  title: ''
  type: Support
  url: https://support.zspace.com/s/
- group: operate
  title: ''
  type: Community
  url: https://dev-community.zspace.com/
- group: start
  title: ''
  type: SignUp
  url: https://login.zspace.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.zspace.com/
- group: agent
  href: https://artifacts.apis.io/zspace/well-known/zspace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zspace-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zspace/authentication/zspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zspace-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zspace/scopes/zspace-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zspace-scopes.yml
- group: design
  href: https://artifacts.apis.io/zspace/conformance/zspace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zspace-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zspace/security/zspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zspace-domain-security.yml
- group: build
  href: https://artifacts.apis.io/zspace/packages/zspace-packages.yml
  title: ''
  type: Packages
  url: packages/zspace-packages.yml
- group: build
  href: https://artifacts.apis.io/zspace/packages/zspace-packages.yml
  title: ''
  type: SDKs
  url: packages/zspace-packages.yml
- group: agent
  href: https://artifacts.apis.io/zspace/llms/zspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zspace-llms.txt
- group: design
  href: https://artifacts.apis.io/zspace/lifecycle/zspace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zspace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zspace/conventions/zspace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zspace-conventions.yml
- group: design
  href: https://artifacts.apis.io/zspace/errors/zspace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zspace-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/zspace/changelog/zspace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zspace-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/zspace/plans/zspace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zspace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zspace/rate-limits/zspace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zspace-rate-limits.yml
created: '2026-09-05'
description: 'zSpace, Inc. (Nasdaq: ZSPC) builds AR/VR learning technology for K-12, career and technical education, and higher education — glasses-free 3D laptops and all-in-one displays (Inspire, Imagine, AIO Pro) paired with a stylus, head tracking, and a catalog of curriculum-aligned applications, models and simulations. Its developer surface is centered on the zSpace Core SDK, a native C API plus a Unity plugin that gives applications access to the display''s stereo frustum, coordinate spaces, tracker devices and targets, stylus buttons, LED and haptics. A first-party developer portal at developer.zspace.com fronts an authenticated web API at api.zspace.com/v2 and a Keycloak OpenID Connect identity provider at auth.zspace.com; product release notes for roughly thirty applications are published from a public updates.zspace.com bucket. zSpace is a publicly traded company (Nasdaq: ZSPC) headquartered in San Jose, California with more than 70 patents, and reports over 2,400 U.S. school,
  technical-center, community-college and university customers.'
image: https://cdn.zspace.com/website-images/zspace-logo.png
layout: provider
modified: '2026-09-05'
name: zSpace
nav: Providers
network: true
overview: 'zSpace is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Augmented Reality, Virtual Reality, and EdTech.


  zSpace''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, changelog, and 17 more developer resources.'
plans:
- name: zSpace Plans Pricing
  plan_count: 0
  slug: zspace-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: zSpace Rate Limits
  slug: zspace-rate-limits
scopes:
- name: zSpace Scopes
  scope_count: 9
  slug: zspace-scopes
  summary_line: 9 scopes
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 18.4
      score: 21.7
      weight: 0.15
    base: 20.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zspace/zspace-2026-10-11T195543.png
security:
- kind: authentication
  name: zSpace Authentication
  slug: zspace-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: zSpace Domain Security
  slug: zspace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zspace
tags:
- Company
- Education
- Augmented Reality
- Virtual Reality
- EdTech
- Hardware
- 3D
- Simulation
- Career and Technical Education
- Developer SDK
website: https://zspace.com/
---

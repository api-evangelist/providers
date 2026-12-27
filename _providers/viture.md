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
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Official C SDK for integrating VITURE XR glasses into applications, providing USB device management, head tracking (IMU / 6DoF VIO), display control and pass-through camera streaming on Linux, macOS, '
  name: VITURE Glasses SDK
  slug: viture-glasses-sdk
- description: Unity SDK for building XR applications on VITURE glasses hardware.
  name: VITURE Unity SDK
  slug: viture-unity-sdk
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/viture/conventions/viture-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viture-conventions.yml
- group: design
  href: https://artifacts.apis.io/viture/lifecycle/viture-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viture-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/viture/errors/viture-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/viture-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/viture/well-known/viture-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viture-well-known.yml
- group: other
  href: https://artifacts.apis.io/viture/hosts/viture-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viture-hosts.yml
- group: other
  href: https://artifacts.apis.io/viture/vendors/viture-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/viture-vendors.yml
- group: build
  href: https://artifacts.apis.io/viture/packages/viture-packages.yml
  title: ''
  type: SDKs
  url: packages/viture-packages.yml
- group: build
  href: https://artifacts.apis.io/viture/packages/viture-packages.yml
  title: ''
  type: Packages
  url: packages/viture-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.viture.com/blog/ultimate-ar-xr-glasses-setup-nintendo-switch-2-gaming-2026
- group: auth
  href: https://artifacts.apis.io/viture/security/viture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.viture.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.viture.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://www.viture.com/developer/glasses-sdk/glasses
- group: docs
  title: Unity SDK
  type: Documentation
  url: https://www.viture.com/developer/unity-sdk/unity
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.viture.com/release-updates/sdk
- group: company
  title: ''
  type: Blog
  url: https://www.viture.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.viture.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.viture.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viture.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viture.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viture
- group: other
  title: ''
  type: X
  url: https://twitter.com/getviture
- group: learn
  title: ''
  type: YouTube
  url: http://youtube.com/c/viture
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/viture
- group: other
  title: ''
  type: Source
  url: https://equityzen.com/company/viture
created: '2026-12-24'
description: VITURE is a consumer electronics company that designs and sells XR (extended reality) glasses and accessories such as the VITURE Pro 2, Luma series and The Beast glasses, neckbands, mobile docks and controllers, giving users wearable large-screen displays for entertainment, gaming and productivity on phones, handhelds, consoles and laptops. Its developer program publishes a native Glasses SDK and a Unity SDK for building XR applications on VITURE hardware.
image: https://www.viture.com/favicon-256.png
layout: provider
modified: '2026-12-24'
name: VITURE
nav: Providers
network: true
overview: 'VITURE is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, XR Glasses, Augmented Reality, Wearables, and Consumer Electronics.


  VITURE''s developer surface includes getting-started guide, documentation, changelog, engineering blog, support, FAQ, YouTube channel, and 18 more developer resources.'
plans:
- name: VITURE Plans Pricing
  plan_count: 0
  slug: viture-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: VITURE Rate Limits
  slug: viture-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 14.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VITURE Domain Security
  slug: viture-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viture
tags:
- Company
- XR Glasses
- Augmented Reality
- Wearables
- Consumer Electronics
- SDK
- Unity
website: https://www.viture.com/
---

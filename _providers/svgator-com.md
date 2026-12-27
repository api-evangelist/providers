---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for SVGator animation platform, enabling creation and export of animated SVGs and Lottie files.
  name: SVGator API
  slug: svgator-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/svgator-com/plans/svgator-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/svgator-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/svgator-com/changelog/svgator-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/svgator-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/svgator-com/conformance/svgator-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/svgator-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/svgator-com/hosts/svgator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svgator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/svgator-com/vendors/svgator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/svgator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.svgator.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.svgator.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.svgator.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.svgator.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.svgator.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.svgator.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.svgator.com/help/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.svgator.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.svgator.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.svgator.com/
- group: auth
  href: https://artifacts.apis.io/svgator-com/security/svgator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svgator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svgator.com/
created: '2026-11-25'
description: SVGator provides an online platform for creating and exporting animated SVGs, Lottie files, and other web‑ready vector animations. Users can design interactive animations with a visual editor, export to formats like GIF, WebP, MP4, and integrate with frameworks such as React Native, Flutter, and web components. The service targets designers, developers, and marketers looking to add lightweight motion graphics to websites, apps, and e‑commerce sites.
image: https://cdn.svgator.com/assets/og-images/main-page-og.jpg
layout: provider
modified: '2026-11-25'
name: SVGator
nav: Providers
network: true
overview: 'SVGator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Animation, Design, SVG, Lottie, and Web.


  SVGator''s developer surface includes changelog, support, pricing, getting-started guide, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: SVGator Plans Pricing
  plan_count: 4
  slug: svgator-com-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
security:
- kind: domain-security
  name: SVGator Domain Security
  slug: svgator-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: svgator-com
tags:
- Animation
- Design
- SVG
- Lottie
- Web
website: https://svgator.com/
---

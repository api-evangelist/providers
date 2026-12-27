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
- description: Vaadin provides a Java framework and platform for building web applications, documented at the developer reference.
  name: Vaadin API
  slug: vaadin-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/vaadin-com/plans/vaadin-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vaadin-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vaadin-com/hosts/vaadin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaadin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaadin-com/vendors/vaadin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vaadin-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaadin.com/terms-of-professional-services
- group: operate
  title: ''
  type: Support
  url: https://vaadin.com/solutions/support
- group: start
  title: ''
  type: SignUp
  url: https://vaadin.com/register
- group: auth
  title: ''
  type: Security
  url: https://vaadin.com/security/2017-05-11
- group: operate
  title: ''
  type: Roadmap
  url: https://vaadin.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaadin.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://vaadin.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://vaadin.com/company/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vaadin
- group: operate
  title: ''
  type: ChangeLog
  url: https://vaadin.com/releases
- group: company
  title: ''
  type: Blog
  url: https://blog.vaadin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://vaadin.com/docs/latest/hilla/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://vaadin.com/docs/latest/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.vaadin.com/
- group: auth
  href: https://artifacts.apis.io/vaadin-com/security/vaadin-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vaadin-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vaadin-com/security/vaadin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaadin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaadin.com/
created: '2026-11-27'
description: Vaadin Ltd. is a Finnish‑based software company that provides a full‑stack Java framework and platform for building modern web applications. Founded in 2000, Vaadin offers open‑source components, a commercial UI framework, cloud services, and extensive developer tools to accelerate enterprise app development worldwide.
image: https://website.vaadin.com/hubfs/Vaadin-OG%20image.png
layout: provider
modified: '2026-11-27'
name: Vaadin
nav: Providers
network: true
overview: 'Vaadin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include UI Components, Java Framework, Enterprise Building Blocks, Migration Toolkit, and Design Services.


  Vaadin''s developer surface includes support, signup flow, pricing, changelog, engineering blog, API reference, getting-started guide, and 13 more developer resources.'
plans:
- name: Vaadin Plans Pricing
  plan_count: 3
  slug: vaadin-com-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 27.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vaadin Domain Security
  slug: vaadin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vaadin Vulnerability Disclosure
  slug: vaadin-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: vaadin-com
tags:
- UI Components
- Java Framework
- Enterprise Building Blocks
- Migration Toolkit
- Design Services
- App Modernization
website: https://vaadin.com/
---

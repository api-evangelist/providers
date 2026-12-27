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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/krepling/plans/krepling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krepling-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/krepling/security/krepling-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/krepling-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/krepling/hosts/krepling-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krepling-hosts.yml
- group: other
  href: https://artifacts.apis.io/krepling/vendors/krepling-vendors.yml
  title: ''
  type: Vendors
  url: vendors/krepling-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.krepling.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.krepling.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.krepling.com/index.php/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Krepling
- group: auth
  href: https://artifacts.apis.io/krepling/security/krepling-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/krepling-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/krepling/security/krepling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krepling-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.krepling.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.krepling.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.krepling.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.krepling.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.krepling.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.krepling.com/careers
- group: operate
  title: ''
  type: Support
  url: https://www.krepling.com/support
- group: commercial
  title: ''
  type: Legal
  url: https://www.krepling.com/legal-overview
coverage:
  checked: '2026-12-05'
  detail: MCP endpoint https://app.krepling.com/api/mcp returns 403, indicating the API is behind authentication.
  evidence:
  - status: 403
    url: https://app.krepling.com/api/mcp
  reason: auth-required
  state: gated
created: '2026-12-05'
description: Krepling provides a centralized commerce building platform that enables merchants to create, manage, and scale e‑commerce experiences without extensive code. The platform offers composable workflows, a wide range of integrations, and tools for personalized buyer journeys, aiming to democratize powerful commerce capabilities for businesses of all sizes.
image: https://cdn.sanity.io/images/2unoqsa0/production/1e3806efb3cad5680e28e1afe7e4ed1bdf897cb7-1200x630.png
layout: provider
modified: '2026-12-05'
name: Krepling
nav: Providers
network: true
overview: 'Krepling is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Platform, Commerce, and Software-as-a-Service.


  Krepling''s developer surface includes documentation, engineering blog, pricing, support, legal docs, and 13 more developer resources.'
plans:
- name: Krepling Plans Pricing
  plan_count: 4
  slug: krepling-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 22.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/krepling/krepling-2026-12-08T223453.png
security:
- kind: domain-security
  name: Krepling Domain Security
  slug: krepling-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Krepling Vulnerability Disclosure
  slug: krepling-vulnerability-disclosure
  summary_line: no policy recorded
slug: krepling
tags:
- Company
- E-Commerce
- Platform
- Commerce
- Software-as-a-Service
- Integration
website: https://www.krepling.com/
---

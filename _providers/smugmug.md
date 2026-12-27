---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The SmugMug REST API provides programmatic access to user accounts, galleries, images, and related resources.
  name: SmugMug API
  slug: smugmug-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/smugmug/plans/smugmug-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smugmug-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/smugmug/authentication/smugmug-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smugmug-authentication.yml
- group: other
  href: https://artifacts.apis.io/smugmug/hosts/smugmug-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smugmug-hosts.yml
- group: other
  href: https://artifacts.apis.io/smugmug/vendors/smugmug-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smugmug-vendors.yml
- group: build
  href: https://artifacts.apis.io/smugmug/packages/smugmug-packages.yml
  title: ''
  type: SDKs
  url: packages/smugmug-packages.yml
- group: build
  href: https://artifacts.apis.io/smugmug/packages/smugmug-packages.yml
  title: ''
  type: Packages
  url: packages/smugmug-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smugmug.com/about/terms
- group: operate
  title: ''
  type: Support
  url: https://help.smugmug.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smugmug.com/about/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smugmug.com/plans
- group: start
  title: ''
  type: Login
  url: https://www.smugmug.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.smugmug.com/
- group: company
  title: ''
  type: Blog
  url: https://www.smugmug.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.smugmug.com/api/v2/doc/reference/user.html
- group: docs
  title: ''
  type: Documentation
  url: https://dev.smugmug.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smugmug
- group: auth
  href: https://artifacts.apis.io/smugmug/security/smugmug-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smugmug-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smugmug.com/
- group: commercial
  href: https://artifacts.apis.io/smugmug/terms/smugmug-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smugmug-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smugmug/privacy/smugmug-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smugmug-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smugmug/eligibility/smugmug-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smugmug-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smugmug/ai-preferences/smugmug-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smugmug-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smugmug/data-license/smugmug-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smugmug-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Developer documentation pages are rendered via JavaScript, preventing automated retrieval of machine‑readable specs.
  evidence:
  - status: 200
    url: https://api.smugmug.com/api/v2/doc/reference/user.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: SmugMug is an online photo sharing, storage, and e‑commerce platform that provides photographers, enthusiasts, and businesses with tools to upload, organize, showcase, and sell images. The service offers customizable galleries, robust privacy controls, integration with third‑party apps, and a marketplace for prints and digital downloads, catering to both personal and professional users.
image: https://cdn.prod.website-files.com/68c846bddb83be493e6f813e/6a4c238191ede1c82169624b_OG-HOME.jpg
layout: provider
modified: '2026-10-28'
name: SmugMug
nav: Providers
network: true
overview: 'SmugMug is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Photography, Photo Sharing, E-Commerce, Cloud Storage, and Software-as-a-Service.


  SmugMug''s developer surface includes authentication, support, pricing, engineering blog, API reference, documentation, and 17 more developer resources.'
plans:
- name: SmugMug Plans Pricing
  plan_count: 3
  slug: smugmug-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smugmug/smugmug-2026-11-03T143401.png
security:
- kind: authentication
  name: SmugMug Authentication
  slug: smugmug-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SmugMug Domain Security
  slug: smugmug-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smugmug
tags:
- Photography
- Photo Sharing
- E-Commerce
- Cloud Storage
- Software-as-a-Service
website: https://smugmug.com/
---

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
api_count: 1
apis:
- description: LifterLMS provides a REST API documented at the Developer Hub reference page.
  name: LifterLMS API
  slug: lifterlms-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lifterlms/plans/lifterlms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lifterlms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lifterlms/changelog/lifterlms-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lifterlms-changelog.yml
- group: design
  href: https://artifacts.apis.io/lifterlms/conformance/lifterlms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lifterlms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lifterlms/llms/lifterlms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifterlms-llms.txt
- group: other
  href: https://artifacts.apis.io/lifterlms/hosts/lifterlms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifterlms-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifterlms/vendors/lifterlms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifterlms-vendors.yml
- group: build
  href: https://artifacts.apis.io/lifterlms/packages/lifterlms-packages.yml
  title: ''
  type: SDKs
  url: packages/lifterlms-packages.yml
- group: build
  href: https://artifacts.apis.io/lifterlms/packages/lifterlms-packages.yml
  title: ''
  type: Packages
  url: packages/lifterlms-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lifterlms.com/terms
- group: operate
  title: ''
  type: Support
  url: https://lifterlms.com/help/
- group: auth
  title: ''
  type: Security
  url: https://lifterlms.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://lifterlms.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://make.lifterlms.com/category/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.lifterlms.com/course/lifterlms-quickstart-course/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.lifterlms.com/rest-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LifterLMS
- group: auth
  href: https://artifacts.apis.io/lifterlms/security/lifterlms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifterlms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifterlms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lifterlms.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lifterlms.com/
- group: company
  title: ''
  type: Blog
  url: https://lifterlms.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lifterlms.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lifterlms.com/privacy-policy
created: '2026-11-16'
description: LifterLMS® is a WordPress plugin that enables creators, educators, and organizations to build, sell, and manage online courses directly on their WordPress sites. It offers a comprehensive LMS solution with features such as course creation, quizzes, assignments, drip content, memberships, and integrations with popular e‑commerce and marketing tools. The platform supports various use‑cases from individual instructors to schools and enterprises, providing flexible pricing plans, extensive documentation, and a developer portal for extending functionality.
image: https://lifterlms.com/wp-content/uploads/2023/03/LifterLMS-home-featured.jpg
layout: provider
modified: '2026-11-16'
name: Lifterlms
nav: Providers
network: true
overview: 'Lifterlms is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include WordPress Plugin, Online Courses, Membership Training, Education Technology, and Course Creation.


  Lifterlms'' developer surface includes changelog, support, getting-started guide, API reference, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Lifterlms Plans Pricing
  plan_count: 4
  slug: lifterlms-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 32.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.18
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifterlms/lifterlms-2026-12-08T224641.png
security:
- kind: domain-security
  name: Lifterlms Domain Security
  slug: lifterlms-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lifterlms
tags:
- WordPress Plugin
- Online Courses
- Membership Training
- Education Technology
- Course Creation
website: https://lifterlms.com/
---

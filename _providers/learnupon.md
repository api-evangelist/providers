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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LearnUpon offers a developer platform for integrating its agentic learning services, as described on the platform pages.
  name: LearnUpon API
  slug: learnupon-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.learnupon.com/security/
- group: agent
  href: https://artifacts.apis.io/learnupon/llms/learnupon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/learnupon-llms.txt
- group: agent
  href: https://artifacts.apis.io/learnupon/well-known/learnupon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/learnupon-well-known.yml
- group: other
  href: https://artifacts.apis.io/learnupon/hosts/learnupon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/learnupon-hosts.yml
- group: other
  href: https://artifacts.apis.io/learnupon/vendors/learnupon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/learnupon-vendors.yml
- group: build
  href: https://artifacts.apis.io/learnupon/packages/learnupon-packages.yml
  title: ''
  type: SDKs
  url: packages/learnupon-packages.yml
- group: build
  href: https://artifacts.apis.io/learnupon/packages/learnupon-packages.yml
  title: ''
  type: Packages
  url: packages/learnupon-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.learnupon.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.learnupon.com/
- group: auth
  title: ''
  type: Security
  url: https://www.learnupon.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.learnupon.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.learnupon.com/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.learnupon.com/store
- group: company
  title: ''
  type: Blog
  url: https://www.learnupon.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.learnupon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LearnUpon
- group: auth
  href: https://artifacts.apis.io/learnupon/security/learnupon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/learnupon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/learnupon/security/learnupon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/learnupon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.learnupon.com/
created: '2026-11-16'
description: LearnUpon provides an agentic learning platform that enables organizations to create, deliver, and manage interactive training courses powered by AI. It supports employee onboarding, customer education, and association training with features like skill gap analysis, learning journeys, analytics, and integrations across enterprise tools. The platform aims to improve learning outcomes and drive business results through personalized, data‑driven experiences.
image: https://www.learnupon.com/wp-content/uploads/LU-Social-Sharing-image-1.png
layout: provider
modified: '2026-11-16'
name: LearnUpon
nav: Providers
network: true
overview: 'LearnUpon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include LMS, Employee Training, Customer Education, Association Learning, and AI‑powered Learning.


  LearnUpon''s developer surface includes support, engineering blog, documentation, and 16 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 18.4
      score: 26.5
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/learnupon/learnupon-2026-12-08T224227.png
security:
- kind: domain-security
  name: LearnUpon Domain Security
  slug: learnupon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LearnUpon Trust Center
  slug: learnupon-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: learnupon
tags:
- LMS
- Employee Training
- Customer Education
- Association Learning
- AI‑powered Learning
- Learning Analytics
- Learning Journeys
website: https://www.learnupon.com/
---

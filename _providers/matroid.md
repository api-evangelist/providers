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
- description: The Matroid API allows programmatic access to build, test and deploy computer vision detectors, including classification, video monitoring, and image search.
  name: Matroid Computer Vision API
  slug: matroid-computer-vision-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/matroid/well-known/matroid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/matroid-security.txt
- group: agent
  href: https://artifacts.apis.io/matroid/well-known/matroid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matroid-well-known.yml
- group: other
  href: https://artifacts.apis.io/matroid/hosts/matroid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matroid-hosts.yml
- group: other
  href: https://artifacts.apis.io/matroid/vendors/matroid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matroid-vendors.yml
- group: build
  href: https://artifacts.apis.io/matroid/packages/matroid-packages.yml
  title: ''
  type: SDKs
  url: packages/matroid-packages.yml
- group: build
  href: https://artifacts.apis.io/matroid/packages/matroid-packages.yml
  title: ''
  type: Packages
  url: packages/matroid-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.matroid.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.matroid.com/support/
- group: auth
  title: ''
  type: Security
  url: https://www.matroid.com/industries/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matroid.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.matroid.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.matroid.com/signin
- group: company
  title: ''
  type: Blog
  url: https://www.matroid.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matroid
- group: auth
  href: https://artifacts.apis.io/matroid/security/matroid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/matroid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/matroid/security/matroid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matroid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.matroid.com
coverage:
  checked: '2026-12-15'
  detail: The API documentation page provides example curl commands but no OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.matroid.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Matroid provides a no‑code computer‑vision platform that enables users to build, train, and deploy AI models for visual inspection across manufacturing, automotive, electronics, aerospace, and other industries. Their solution automates defect detection, quality control, and safety monitoring, offering pre‑made detectors and custom model creation without requiring deep machine‑learning expertise.
image: https://www.matroid.com/wp-content/uploads/2025/01/Homepage_Single_Image_1.jpg
layout: provider
modified: '2026-12-15'
name: Matroid
nav: Providers
network: true
overview: 'Matroid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Computer Vision, No-Code AI, Inspection, and Manufacturing.


  Matroid''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Matroid Domain Security
  slug: matroid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Matroid Vulnerability Disclosure
  slug: matroid-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: matroid
tags:
- Company
- Computer Vision
- No-Code AI
- Inspection
- Manufacturing
website: https://www.matroid.com
---

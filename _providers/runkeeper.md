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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/runkeeper/hosts/runkeeper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runkeeper-hosts.yml
- group: other
  href: https://artifacts.apis.io/runkeeper/vendors/runkeeper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runkeeper-vendors.yml
- group: build
  href: https://artifacts.apis.io/runkeeper/packages/runkeeper-packages.yml
  title: ''
  type: SDKs
  url: packages/runkeeper-packages.yml
- group: build
  href: https://artifacts.apis.io/runkeeper/packages/runkeeper-packages.yml
  title: ''
  type: Packages
  url: packages/runkeeper-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runkeeper.com/cms/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runkeeper.com/cms/privacy-policies/
- group: company
  title: ''
  type: Blog
  url: https://runkeeper.com/cms/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.runkeeper.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Runkeeper
- group: auth
  href: https://artifacts.apis.io/runkeeper/security/runkeeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runkeeper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runkeeper.com/
- group: commercial
  href: https://artifacts.apis.io/runkeeper/terms/runkeeper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runkeeper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runkeeper/eligibility/runkeeper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runkeeper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/runkeeper/ai-preferences/runkeeper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/runkeeper-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/runkeeper/data-license/runkeeper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runkeeper-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: Documentation pages are HTML rendered without machine‑readable specs.
  evidence:
  - status: 200
    url: https://runkeeper.com/cms/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: Runkeeper provides a social fitness platform and mobile app that helps users track runs, set goals, and join a community of runners. The service offers GPS‑based activity logging, training plans, and integration with wearables, enabling users to monitor progress, share achievements, and stay motivated through challenges and social features.
image: https://runkeeper.com/cms/wp-content/uploads/sites/4/2023/01/SS23_Runkeeper_Rebrand_Social_Launch-Comms_FacebookPost_02_1920x1080.jpg
layout: provider
modified: '2026-10-26'
name: Runkeeper
nav: Providers
network: true
overview: 'Runkeeper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Social, Mobile App, Tracking, and Community.


  Runkeeper''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runkeeper/runkeeper-2026-11-03T142535.png
security:
- kind: domain-security
  name: Runkeeper Domain Security
  slug: runkeeper-domain-security
  summary_line: TLSv1.3 · DMARC
slug: runkeeper
tags:
- Fitness
- Social
- Mobile App
- Tracking
- Community
- Health
website: https://runkeeper.com/
---

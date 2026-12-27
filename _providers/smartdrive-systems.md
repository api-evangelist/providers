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
  href: https://artifacts.apis.io/smartdrive-systems/hosts/smartdrive-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartdrive-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartdrive-systems/vendors/smartdrive-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartdrive-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartdrive.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartdrive.net/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.smartdrive.net/newsroom/
- group: start
  title: ''
  type: Login
  url: https://secure.smartdrive.net/login
- group: other
  title: ''
  type: Leadership
  url: https://www.smartdrive.net/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.smartdrive.net/blog/
- group: auth
  href: https://artifacts.apis.io/smartdrive-systems/security/smartdrive-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartdrive-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartdrive.net
- group: commercial
  href: https://artifacts.apis.io/smartdrive-systems/terms/smartdrive-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartdrive-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartdrive-systems/eligibility/smartdrive-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartdrive-systems-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smartdrive-systems/ai-preferences/smartdrive-systems-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smartdrive-systems-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smartdrive-systems/data-license/smartdrive-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartdrive-systems-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.smartdrive.net
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: SmartDrive provides video‑based safety programs and a transportation intelligence platform that combine video analytics, telematics, compliance applications and predictive analytics. The solutions are offered to commercial trucking, transit, oil and gas, waste and recycling, construction, government, private fleet and distribution customers to improve driver performance, reduce collisions and lower operational costs.
image: https://www.smartdrive.net/wp-content/uploads/2024/04/knnightrrans.png
layout: provider
modified: '2026-10-22'
name: SmartDrive Systems
nav: Providers
network: true
overview: 'SmartDrive Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video Safety, Transportation Intelligence, Fleet Management, Telematics, and Compliance.


  SmartDrive Systems'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smartdrive-systems/smartdrive-systems-2026-11-03T143341.png
security:
- kind: domain-security
  name: SmartDrive Systems Domain Security
  slug: smartdrive-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smartdrive-systems
tags:
- Video Safety
- Transportation Intelligence
- Fleet Management
- Telematics
- Compliance
- Analytics
website: https://www.smartdrive.net
---

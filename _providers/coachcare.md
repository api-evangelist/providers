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
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Coachcare provides remote care management services.
  name: Coachcare API
  slug: coachcare-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/coachcare/vendors/coachcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coachcare-vendors.yml
- group: other
  href: https://artifacts.apis.io/coachcare/hosts/coachcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coachcare-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coachcare.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.coachcare.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coachcare.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.coachcare.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://www.coachcare.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coachcare
- group: auth
  href: https://artifacts.apis.io/coachcare/security/coachcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coachcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coachcare.com
- group: commercial
  href: https://artifacts.apis.io/coachcare/terms/coachcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coachcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coachcare/privacy/coachcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coachcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coachcare/eligibility/coachcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coachcare-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coachcare/data-license/coachcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coachcare-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://dashboard.coachcare.com/mcp
  - status: 401
    url: https://support.coachcare.com/mcp
  - status: 200
    url: https://www.coachcare.com
  - status: 403
    url: https://equityzen.com/company/coachcare
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Coachcare provides a comprehensive remote care management platform that connects patients, clinicians, and care teams through integrated digital tools. Their services include chronic care management, remote patient monitoring, diabetes management, and other Medicare‑covered programs, enabling scalable, high‑touch care delivery across large health systems. The platform offers APIs for data exchange, EHR integration, and device connectivity, supporting clinicians with alerts, task management, and analytics to improve outcomes and operational efficiency.
image: https://www.coachcare.com/wp-content/uploads/2024/08/Radically-simplifying-remote-care-management-programs.png
layout: provider
modified: '2026-10-09'
name: Coachcare
nav: Providers
network: true
overview: 'Coachcare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Care Management, EHR Integration, Clinical Services, Chronic Care Management, and Remote Patient Monitoring.


  Coachcare''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.23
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
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coachcare/coachcare-2026-11-03T124650.png
security:
- kind: domain-security
  name: Coachcare Domain Security
  slug: coachcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coachcare
tags:
- Remote Care Management
- EHR Integration
- Clinical Services
- Chronic Care Management
- Remote Patient Monitoring
- Value-Based Care
website: https://www.coachcare.com
---

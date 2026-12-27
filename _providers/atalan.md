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
  href: https://artifacts.apis.io/atalan/hosts/atalan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atalan-hosts.yml
- group: other
  href: https://artifacts.apis.io/atalan/vendors/atalan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atalan-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atalan/security/atalan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atalan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atalan.com
- group: docs
  title: ''
  type: Documentation
  url: https://atalan.com/access-hub/
- group: docs
  title: ''
  type: APIReference
  url: https://atalan.com/access-outreach/
- group: start
  title: ''
  type: GettingStarted
  url: https://atalan.com/about/
- group: company
  title: ''
  type: Blog
  url: https://atalan.com/newsroom/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atalan.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atalan.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/atalan/terms/atalan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atalan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atalan/privacy/atalan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atalan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atalan/eligibility/atalan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atalan-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/atalan/data-license/atalan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atalan-data-license.yml
created: '2026-09-26'
description: Atalan provides a technology-enabled clinical partnership that gives doctors, medical centers, and hospitals unprecedented access to a network of leading clinical laboratories. By offering a comprehensive platform with tools, dashboards, and outreach services, Atalan streamlines lab testing, results delivery, and partnership management, improving diagnostic decision-making and patient outcomes across the United States.
image: https://atalan.com/wp-content/uploads/2023/09/atalan-newsroom-featured.jpg
layout: provider
modified: '2026-09-26'
name: Atalan
nav: Providers
network: true
overview: 'Atalan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Laboratory, Diagnostics, Platform, and Access.


  Atalan''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 16.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.04
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance: null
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
screenshot: https://apis.io/screenshots/atalan/atalan-2026-10-11T100644.png
security:
- kind: domain-security
  name: Atalan Domain Security
  slug: atalan-domain-security
  summary_line: TLSv1.3
slug: atalan
tags:
- Healthcare
- Laboratory
- Diagnostics
- Platform
- Access
website: https://www.atalan.com
---

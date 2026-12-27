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
  href: https://artifacts.apis.io/eljunllc/hosts/eljunllc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eljunllc-hosts.yml
- group: other
  href: https://artifacts.apis.io/eljunllc/vendors/eljunllc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eljunllc-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eljunllc.com/
- group: auth
  title: ''
  type: Security
  url: https://www.eljunllc.com/security
- group: auth
  href: https://artifacts.apis.io/eljunllc/security/eljunllc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eljunllc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eljunllc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eljunllc.com/product
- group: docs
  title: ''
  type: APIReference
  url: https://www.eljunllc.com/product
- group: start
  title: ''
  type: GettingStarted
  url: https://www.eljunllc.com/about-2
- group: operate
  title: ''
  type: Support
  url: https://www.eljunllc.com/contact-1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eljunllc.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.eljunllc.com/careers
- group: other
  href: https://artifacts.apis.io/eljunllc/privacy/eljunllc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eljunllc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eljunllc/compliance/eljunllc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eljunllc-compliance.yml
created: '2026-10-20'
description: Eljun LLC is a veteran‑owned small business providing HRIS integration and data automation solutions, primarily focused on UKG Pro and Workday HCM. Their flagship Turn‑Key Connector enables seamless data parity between payroll and HR systems, offering robust, scalable integration, reporting, and process improvement services. Co‑founded by a SpaceX HR‑tech alumnus, Eljun serves enterprises seeking reliable HR integration automation.
image: http://static1.squarespace.com/static/5c603fefa09a7e2bba527969/t/5f0dcff1d95d7b59b35ace40/1594740741776/web-banner.png?format=1500w
layout: provider
modified: '2026-10-20'
name: Eljun
nav: Providers
network: true
overview: 'Eljun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include HRIS, Integration, Automation, UKG, and Workday.


  Eljun''s developer surface includes documentation, API reference, getting-started guide, support, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 18.8
      score: 17.2
      weight: 0.15
    base: 17.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eljunllc/eljunllc-2026-11-03T131426.png
security:
- kind: domain-security
  name: Eljun Domain Security
  slug: eljunllc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eljunllc
tags:
- HRIS
- Integration
- Automation
- UKG
- Workday
website: https://www.eljunllc.com/
---

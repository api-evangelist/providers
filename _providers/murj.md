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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/murj/vendors/murj-vendors.yml
  title: ''
  type: Vendors
  url: vendors/murj-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://murj.com/security/
- group: agent
  href: https://artifacts.apis.io/murj/llms/murj-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/murj-llms.txt
- group: auth
  href: https://artifacts.apis.io/murj/well-known/murj-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/murj-help-security.txt
- group: agent
  href: https://artifacts.apis.io/murj/well-known/murj-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/murj-well-known.yml
- group: other
  href: https://artifacts.apis.io/murj/hosts/murj-hosts.yml
  title: ''
  type: Hosts
  url: hosts/murj-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://murj.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.murj.com/en/
- group: auth
  title: ''
  type: Security
  url: https://murj.com/security/
- group: company
  title: ''
  type: Blog
  url: https://murj.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.murj.com/
- group: auth
  href: https://artifacts.apis.io/murj/security/murj-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/murj-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/murj/security/murj-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murj-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://murj.com
- group: commercial
  href: https://artifacts.apis.io/murj/terms/murj-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/murj-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/murj/compliance/murj-compliance.yml
  title: ''
  type: Attestations
  url: compliance/murj-compliance.yml
- group: other
  href: https://artifacts.apis.io/murj/eligibility/murj-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/murj-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/murj/data-license/murj-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/murj-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://help.murj.com/mcp
  - status: 200
    url: https://murj.com
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Murj provides a suite of software solutions for cardiology practices, including a CIED management platform, integrated heart‑failure monitoring, ambulatory cardiac monitoring, remote patient monitoring, pulmonary artery pressure monitoring, and clinical services. The products are designed to help clinics manage cardiac devices and patient data, streamline workflows, and improve care delivery.
layout: provider
modified: '2026-10-24'
name: Murj
nav: Providers
network: true
overview: 'Murj is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cardiac Device Management, Remote Patient Monitoring, Heart Failure Monitoring, Ambulatory Cardiac Monitoring, and Pulmonary Artery Pressure Monitoring.


  Murj''s developer surface includes support, engineering blog, documentation, and 15 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 12.1
      score: 14.8
      weight: 0.15
    base: 17.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/murj/murj-2026-11-03T135920.png
security:
- kind: domain-security
  name: Murj Domain Security
  slug: murj-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Murj Trust Center
  slug: murj-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: murj
tags:
- Cardiac Device Management
- Remote Patient Monitoring
- Heart Failure Monitoring
- Ambulatory Cardiac Monitoring
- Pulmonary Artery Pressure Monitoring
- Clinical Services
website: https://murj.com
---

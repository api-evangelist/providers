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
- group: auth
  title: ''
  type: Compliance
  url: https://www.banquethealth.com/security
- group: design
  href: https://artifacts.apis.io/banquet-health/conformance/banquet-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/banquet-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/banquet-health/hosts/banquet-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banquet-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/banquet-health/vendors/banquet-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banquet-health-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.banquethealth.com/security
- group: auth
  href: https://artifacts.apis.io/banquet-health/security/banquet-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/banquet-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/banquet-health/security/banquet-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banquet-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.banquethealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.banquethealth.com/product
- group: company
  title: ''
  type: Blog
  url: https://www.banquethealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.banquethealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.banquethealth.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/banquet-health/terms/banquet-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/banquet-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/banquet-health/privacy/banquet-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/banquet-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/banquet-health/compliance/banquet-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/banquet-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/banquet-health/eligibility/banquet-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/banquet-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/banquet-health/data-license/banquet-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/banquet-health-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract found on the provider’s website.
  evidence:
  - status: 200
    url: https://www.banquethealth.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Banquet Health provides a modern software platform that transforms hospital foodservice operations. It automates meal management, reduces errors, ensures compliance, integrates with EMR systems, and improves patient satisfaction by delivering the right meal at the right time. The solution helps healthcare providers cut food waste, boost operational efficiency, and enhance the overall patient experience through personalized menus and real-time ordering.
image: https://cdn.prod.website-files.com/67e6f68dda498227a52ed667/681e26eb685db945bd71eb8b_5de154fe29d586b4e9a017fed43cdaf2_Frame%201410124021.png
layout: provider
modified: '2026-09-27'
name: Banquet Health
nav: Providers
network: true
overview: 'Banquet Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food Service Management, Hospital Software, Meal Management, Healthcare Analytics, and Clinical Nutrition.


  Banquet Health''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    base: 20.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/banquet-health/banquet-health-2026-10-11T101531.png
security:
- kind: domain-security
  name: Banquet Health Domain Security
  slug: banquet-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Banquet Health Trust Center
  slug: banquet-health-trust-center
  summary_line: SOC 2, HIPAA
slug: banquet-health
tags:
- Food Service Management
- Hospital Software
- Meal Management
- Healthcare Analytics
- Clinical Nutrition
website: https://www.banquethealth.com
---

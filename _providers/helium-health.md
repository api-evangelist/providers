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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/helium-health/lifecycle/helium-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/helium-health-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/helium-health/hosts/helium-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helium-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/helium-health/integrations/helium-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/helium-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/helium-health/vendors/helium-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helium-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/helium-health/security/helium-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helium-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heliumhealth.com/
- group: operate
  title: ''
  type: Support
  url: https://support.heliumhealth.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://heliumhealth.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heliumhealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heliumhealth.com/privacy-notice/
- group: auth
  title: ''
  type: Security
  url: https://heliumhealth.com/information-security-policy/
- group: company
  title: ''
  type: About
  url: https://heliumhealth.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://heliumhealth.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heliumhealth/
- group: other
  title: ''
  type: X
  url: https://twitter.com/heliumhealth
created: '2026-12-16'
description: 'Helium Health is a Y Combinator-backed African healthtech company headquartered in Lagos, Nigeria, with an office in Nairobi, Kenya. It provides digital tools and financing for healthcare providers: HeliumOS, an operating system for hospitals and clinics; HeliumDoc for provider-patient interaction; MyHelium; HeliumCredit and HeliumWallet financial products; and public health and data-and-insights partnerships with governments and global health organizations.'
image: https://heliumhealth.com/wp-content/uploads/2023/06/HH-FAVICON.ico
layout: provider
modified: '2026-12-16'
name: Helium Health
nav: Providers
network: true
overview: 'Helium Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Electronic Health Records, and Hospital Management.


  Helium Health''s developer surface includes support, engineering blog, and 13 more developer resources.'
plans:
- name: Helium Health Plans Pricing
  plan_count: 0
  slug: helium-health-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Helium Health Rate Limits
  slug: helium-health-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 12.1
      score: 12.7
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Helium Health Domain Security
  slug: helium-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: helium-health
tags:
- Company
- Healthcare
- Health Tech
- Electronic Health Records
- Hospital Management
- Healthcare Financing
- Africa
website: https://heliumhealth.com/
---

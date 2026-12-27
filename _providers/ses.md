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
- group: company
  title: ''
  type: Blog
  url: https://www.ses.com/insights
- group: other
  href: https://artifacts.apis.io/ses/hosts/ses-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ses-hosts.yml
- group: other
  href: https://artifacts.apis.io/ses/vendors/ses-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ses-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ses/security/ses-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ses-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ses.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ses.com/v2/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ses.com/v2/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.ses.com/v2/cookie-policy
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.ses.com/v2/ses-vulnerability-disclosure-policy
- group: other
  title: ''
  type: VendorInformation
  url: https://www.ses.com/v2/vendor-information
- group: company
  title: ''
  type: AboutUs
  url: https://www.ses.com/v2/company/about-us
- group: commercial
  href: https://artifacts.apis.io/ses/terms/ses-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ses-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ses/privacy/ses-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ses-privacy-policy.yml
created: '2026-09-22'
description: SES (Société Européenne des Satellites) is a leading satellite operator providing global communications services, including broadband internet, broadcast, and secure government connectivity. The company designs, builds, and operates a fleet of geostationary and medium Earth orbit satellites, delivering resilient, high‑throughput connectivity to enterprises, governments, and consumers worldwide. SES focuses on innovative solutions for aviation, maritime, energy, and digital infrastructure, emphasizing sustainability and advanced technology integration across its network.
layout: provider
modified: '2026-10-06'
name: SES
nav: Providers
network: true
overview: 'SES is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Satellite, Communications, Aerospace, Enterprise, and Government.


  SES''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 13.3
      score: 19.6
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 9.5
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ses/ses-2026-10-11T125736.png
security:
- kind: domain-security
  name: SES Domain Security
  slug: ses-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ses
tags:
- Satellite
- Communications
- Aerospace
- Enterprise
- Government
- Innovation
website: https://www.ses.com/
---

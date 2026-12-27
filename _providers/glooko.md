---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://glooko.com/feed/
- group: company
  title: ''
  type: Website
  url: https://glooko.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.glooko.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.glooko.com/
- group: operate
  title: ''
  type: Support
  url: https://support.glooko.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://glooko.com/blog/
- group: company
  title: ''
  type: Partners
  url: https://glooko.com/partners/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glooko.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glooko.com/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://glooko.com/trust-privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://glooko.com/trust-privacy/
- group: auth
  title: ''
  type: Security
  url: https://glooko.com/trust-privacy/
- group: design
  href: https://artifacts.apis.io/glooko/conformance/glooko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glooko-conformance.yml
- group: auth
  href: https://artifacts.apis.io/glooko/security/glooko-trust-center.yml
  title: Glooko Trust & Security (artifact)
  type: TrustCenter
  url: security/glooko-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/glooko/security/glooko-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glooko-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glooko/security/glooko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glooko-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/glooko/authentication/glooko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glooko-authentication.yml
- group: agent
  href: https://artifacts.apis.io/glooko/llms/glooko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glooko-llms.txt
- group: commercial
  href: https://artifacts.apis.io/glooko/terms/glooko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glooko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glooko/privacy/glooko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glooko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glooko/compliance/glooko-compliance.yml
  title: ''
  type: Attestations
  url: compliance/glooko-compliance.yml
- group: other
  href: https://artifacts.apis.io/glooko/eligibility/glooko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glooko-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/glooko/data-license/glooko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glooko-data-license.yml
created: '2026-07-17'
description: Glooko is a diabetes and cardiometabolic data management platform that unifies data from more than 200 diabetes and health monitoring devices (blood glucose meters, continuous glucose monitors, insulin pumps and pens, and connected health devices) into a single view for people with diabetes and their care teams. The platform streamlines clinical workflows, surfaces actionable insights and population-level analytics for healthcare providers, and supports remote patient monitoring, virtual care, and life-sciences research using real-world device data. Glooko integrates with major electronic health record (EHR) systems via SMART on FHIR and offers an API and EHR integration program for device manufacturers, pharmaceutical companies, health systems, and digital health partners. Glooko also delivers EndoTool, an inpatient glucose management system, through its acquisition of Monarch Medical Technologies.
image: https://glooko.com/wp-content/uploads/2025/08/Glooko-Home-Featured-Image.png
layout: provider
modified: '2026-10-06'
name: Glooko
nav: Providers
network: true
overview: 'Glooko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diabetes, Diabetes Management, Healthcare, and Digital Health.


  Glooko''s developer surface includes documentation, support, engineering blog, authentication, and 19 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 12.1
      score: 35.5
      weight: 0.15
    base: 22.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.55
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 25.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 3
    matched_via: tags
    regime: Health
    regime_id: health
    score: 35.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glooko/glooko-2026-07-25T215919.png
security:
- kind: authentication
  name: Glooko Authentication
  slug: glooko-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Glooko Domain Security
  slug: glooko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Glooko Vulnerability Disclosure
  slug: glooko-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Glooko Trust Center
  slug: glooko-trust-center
  summary_line: ISO 27001, SOC 2 Type II, SOC 3, HITRUST r2, HIPAA, GDPR, CCPA, LGPD, CE Mark (Glooko XT, France), NHS Data Security and Protection Toolkit (UK)
slug: glooko
tags:
- Company
- Diabetes
- Diabetes Management
- Healthcare
- Digital Health
- Remote Patient Monitoring
- Medical Devices
- EHR Integration
- FHIR
- Interoperability
- Chronic Care
- Life Sciences
website: https://glooko.com/
---

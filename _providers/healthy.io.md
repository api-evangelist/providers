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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/healthy.io/security/healthy.io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthy.io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthy.io/
- group: company
  title: ''
  type: About
  url: https://healthy.io/about-us/
- group: operate
  title: ''
  type: Support
  url: https://healthy.io/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HealthyIO
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthy.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthy.io/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://healthy.io/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://healthy.io/trust-center/compliance/certifications
- group: auth
  title: ''
  type: Security
  url: https://healthy.io/trust-center/security/reporting-suspected-vulnerabilities
- group: company
  title: ''
  type: Careers
  url: https://healthy.io/careers/
- group: other
  title: ''
  type: Patents
  url: https://healthy.io/patents/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/healthy.io-stock
- group: auth
  href: https://artifacts.apis.io/healthy.io/security/healthy.io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/healthy.io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/healthy.io/conformance/healthy.io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthy.io-conformance.yml
- group: build
  href: https://artifacts.apis.io/healthy.io/packages/healthy.io-packages.yml
  title: ''
  type: Packages
  url: packages/healthy.io-packages.yml
- group: design
  href: https://artifacts.apis.io/healthy.io/lifecycle/healthy.io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/healthy.io-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/healthy.io/plans/healthy.io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/healthy.io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/healthy.io/llms/healthy.io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthy.io-llms.txt
- group: commercial
  href: https://artifacts.apis.io/healthy.io/terms/healthy.io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/healthy.io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/healthy.io/eligibility/healthy.io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/healthy.io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/healthy.io/ai-preferences/healthy.io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/healthy.io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/healthy.io/data-license/healthy.io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/healthy.io-data-license.yml
- group: other
  href: https://artifacts.apis.io/healthy.io/privacy/healthy.io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/healthy.io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/healthy.io/compliance/healthy.io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/healthy.io-compliance.yml
coverage:
  checked: '2026-08-22'
  detail: Healthy.io runs a documentation host and a status host, but both docs.healthy.io and status.healthy.io 302-redirect every path to a healthyio.cloudflareaccess.com SSO login, so the EMR/SMART-on-FHIR integration surface the homepage advertises cannot be read, parsed or evaluated by anyone without a Healthy.io identity.
  evidence:
  - status: 302
    url: https://docs.healthy.io/
  - status: 302
    url: https://status.healthy.io/
  - status: 404
    url: https://healthy.io/.well-known/smart-configuration
  - status: 404
    url: https://healthy.io/developers
  reason: partner-login
  state: gated
created: '2026-08-22'
description: Healthy.io is a digital-health company that turns an ordinary smartphone camera into a clinical-grade measurement device, using colorimetric analysis, computer vision and machine learning trained on more than a million tagged color-spectrum images. Its Minuteful product line covers home urinalysis for chronic kidney disease (Minuteful Kidney, FDA 510(k) cleared and CE marked), urinary tract infection testing (Minuteful UTI), a ten-parameter urinalysis panel (Minuteful 10), and digitized chronic wound assessment (Minuteful for Wound). The company sells to health systems, provider groups and payers - including Medicare Advantage and nonprofit health plans - rather than to developers, and states that its technology integrates into most EMRs via SMART on FHIR. Healthy.io operates from Boston, London and Tel Aviv, and publishes a detailed public trust center covering security, privacy, availability and compliance, including a coordinated vulnerability disclosure policy.
image: https://www.datocms-assets.com/38808/1614769561-homepage-thumbnail-min.jpg
layout: provider
modified: '2026-08-22'
name: Healthy.io
nav: Providers
network: true
overview: 'Healthy.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Medical Devices.


  Healthy.io''s developer surface includes support and 24 more developer resources.'
plans:
- name: Healthy.io Plans Pricing
  plan_count: 0
  slug: healthy.io-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 12.1
      score: 23.7
      weight: 0.15
    base: 19.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 21.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthy.io/healthy.io-2026-09-02T145712.png
security:
- kind: domain-security
  name: Healthy.io Domain Security
  slug: healthy.io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Healthy.io Vulnerability Disclosure
  slug: healthy.io-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Healthy.io Trust Center
  slug: healthy.io-trust-center
  summary_line: ISO/IEC 27001:2013, ISO 22301:2019, ISO 13485:2016, HITRUST, UK Cyber Essentials, NHS Data Security and Protection Toolkit
slug: healthy.io
tags:
- Company
- Health
- Healthcare
- Digital Health
- Medical Devices
- Diagnostics
- Urinalysis
- Kidney Care
- Wound Care
- Computer Vision
- Remote Patient Monitoring
- Telehealth
- SMART on FHIR
- HIPAA
website: https://healthy.io/
---

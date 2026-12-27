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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.aidoc.com
- group: company
  title: ''
  type: Blog
  url: https://www.aidoc.com/learn/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.aidoc.com/about/contact-support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aidoc.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aidoc.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.aidoc.com/about/security-privacy/
- group: auth
  href: https://artifacts.apis.io/aidoc/well-known/aidoc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aidoc-security.txt
- group: agent
  href: https://artifacts.apis.io/aidoc/well-known/aidoc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aidoc-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aidoc/security/aidoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidoc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aidoc/security/aidoc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aidoc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aidoc/security/aidoc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aidoc-trust-center.yml
- group: design
  href: https://artifacts.apis.io/aidoc/conformance/aidoc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aidoc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aidoc/llms/aidoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aidoc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aidoc/terms/aidoc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aidoc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aidoc/privacy/aidoc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aidoc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aidoc/compliance/aidoc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aidoc-compliance.yml
- group: other
  href: https://artifacts.apis.io/aidoc/eligibility/aidoc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aidoc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aidoc/ai-preferences/aidoc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aidoc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aidoc/data-license/aidoc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aidoc-data-license.yml
created: '2026-07-17'
description: Aidoc is a clinical artificial intelligence company whose aiOS platform runs, orchestrates, and governs FDA-cleared clinical AI across health systems. Its modules span radiology, cardiology, neurovascular, and vascular care — detecting acute findings (stroke, pulmonary embolism, brain aneurysm, incidental findings) and coordinating care teams at the point of care. aiOS is a vendor-neutral platform that runs both Aidoc and third-party algorithms and integrates into existing hospital IT stacks (PACS, EHR, mobile) using standard healthcare interoperability protocols (DICOM, HL7, FHIR) rather than a public developer REST API. Aidoc reports adoption across more than 1,600 medical centers worldwide. Surfaced as a general-catalyst portfolio company and enriched here for security posture, interoperability conformance, and identity; no public developer API surface is published.
image: https://www.aidoc.com/wp-content/uploads/Aidoc-Homepage-Featured-Image.jpg
layout: provider
modified: '2026-07-17'
name: Aidoc
nav: Providers
network: true
overview: 'Aidoc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical AI, Medical Imaging, and Radiology.


  Aidoc''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.58
      facet: regulatory
      mean: 12.1
      score: 29.3
      weight: 0.15
    base: 18.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aidoc/aidoc-2026-07-25T195350.png
security:
- kind: domain-security
  name: Aidoc Domain Security
  slug: aidoc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aidoc Vulnerability Disclosure
  slug: aidoc-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Aidoc Trust Center
  slug: aidoc-trust-center
  summary_line: trust center published
slug: aidoc
tags:
- Company
- Healthcare
- Clinical AI
- Medical Imaging
- Radiology
- Artificial Intelligence
- Interoperability
- FHIR
website: https://www.aidoc.com
---

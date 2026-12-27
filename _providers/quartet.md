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
  type: Blog
  url: https://www.quartethealth.com/press/
- group: other
  title: NeuroFlow
  type: ParentCompany
  url: https://apis.io/providers/neuroflow/
- group: auth
  href: https://artifacts.apis.io/quartet/security/quartet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quartet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quartet/security/quartet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quartet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quartet/security/quartet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quartet-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/quartet/conformance/quartet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quartet-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.quartethealth.com/security/
- group: agent
  href: https://artifacts.apis.io/quartet/well-known/quartet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quartet-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.quartethealth.com
- group: auth
  title: ''
  type: Security
  url: https://www.quartethealth.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quartethealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quartethealth.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://www.quartethealth.com/contact/
- group: commercial
  href: https://artifacts.apis.io/quartet/terms/quartet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quartet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quartet/privacy/quartet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quartet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quartet/compliance/quartet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/quartet-compliance.yml
- group: other
  href: https://artifacts.apis.io/quartet/eligibility/quartet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quartet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quartet/ai-preferences/quartet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quartet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quartet/data-license/quartet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quartet-data-license.yml
created: '2026-07-17'
description: Quartet Health is a value-based behavioral healthcare enablement and delivery platform that identifies, engages, and connects patients with mental health services across 39 states. It serves health plans, health systems, and community mental health centers with care coordination, patient-to-provider matching, and direct delivery of behavioral health care through its own medical group, focused on whole-person care for individuals with serious mental illness and other behavioral health needs. Quartet was acquired by NeuroFlow. Added to the API Evangelist network as a life-sciences company profile; the public site exposes no developer or API surface, but does publish a substantive security and compliance program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quartet.png
layout: provider
modified: '2026-10-06'
name: Quartet Health
nav: Providers
network: true
overview: 'Quartet Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Behavioral Health, Mental Health, and Healthcare.


  Quartet Health''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 21.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quartet/quartet-2026-09-02T152630.png
security:
- kind: domain-security
  name: Quartet Health Domain Security
  slug: quartet-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Quartet Health Vulnerability Disclosure
  slug: quartet-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Quartet Health Trust Center
  slug: quartet-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, ISO 27001, HIPAA/HITECH, PCI DSS, FedRAMP, HITRUST CSF
slug: quartet
tags:
- Company
- Life Sciences
- Behavioral Health
- Mental Health
- Healthcare
- Care Coordination
- Value-Based Care
- Digital Health
website: https://www.quartethealth.com
---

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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/smithrx/security/smithrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smithrx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smithrx.com/
- group: company
  title: ''
  type: Blog
  url: https://smithrx.com/blog
- group: operate
  title: ''
  type: Support
  url: https://smithrx.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://smithrx.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smithrx.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smithrx.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://member.mysmithrx.com/login
- group: start
  title: ''
  type: MemberPortal
  url: https://smithrx.com/portal
- group: start
  title: ''
  type: PartnerPortal
  url: https://partner.mysmithrx.com/
- group: company
  title: ''
  type: Careers
  url: https://smithrx.com/careers
- group: company
  title: ''
  type: News
  url: https://smithrx.com/news
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/smithrx_stock/
- group: auth
  title: ''
  type: Security
  url: https://smithrx.com/security
- group: auth
  href: https://artifacts.apis.io/smithrx/security/smithrx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smithrx-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.smithrx.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.smithrx.com/
- group: other
  title: ''
  type: Accreditation
  url: https://accreditnet.urac.org/directory/#/accreditation/PBM010015/info
- group: design
  href: https://artifacts.apis.io/smithrx/conformance/smithrx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smithrx-conformance.yml
- group: design
  href: https://artifacts.apis.io/smithrx/lifecycle/smithrx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smithrx-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/smithrx/llms/smithrx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smithrx-llms.txt
- group: commercial
  href: https://artifacts.apis.io/smithrx/terms/smithrx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smithrx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smithrx/privacy/smithrx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smithrx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smithrx/compliance/smithrx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smithrx-compliance.yml
- group: other
  href: https://artifacts.apis.io/smithrx/eligibility/smithrx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smithrx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smithrx/ai-preferences/smithrx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smithrx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smithrx/data-license/smithrx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smithrx-data-license.yml
created: '2026-08-02'
description: SmithRx (legal entity Smith Health, Inc.) is a pass-through pharmacy benefit manager (PBM) for self-insured employers, founded by Jake Frenz. It operates its own in-house claims adjudication platform and a "Drug Pathways Engine" that routes every pharmacy claim to the lowest net cost pathway across drug selection, source and pricing. SmithRx sells through brokers, TPAs and benefits consultants, serves members through a member portal, and serves brokers and TPAs through a partner portal. It is URAC-accredited for Pharmacy Benefit Management. SmithRx publishes no public developer portal, API documentation or machine-readable API contract; its platform marketing describes "secure APIs" used to connect a customer plan to existing vendors, but that surface is private and partner-gated.
image: https://framerusercontent.com/images/WlIGH06EWF670OjheE0Qs5kYuxE.jpg
layout: provider
modified: '2026-08-02'
name: SmithRx
nav: Providers
network: true
overview: 'SmithRx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Pharmacy Benefit Management, and Prescription Drugs.


  SmithRx''s developer surface includes engineering blog, support, FAQ, product news, and 23 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 16.6
      score: 29.0
      weight: 0.15
    base: 22.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.31
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 24.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smithrx/smithrx-2026-09-02T155947.png
security:
- kind: domain-security
  name: SmithRx Domain Security
  slug: smithrx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SmithRx Vulnerability Disclosure
  slug: smithrx-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: SmithRx Trust Center
  slug: smithrx-trust-center
  summary_line: SOC 2, HIPAA
slug: smithrx
tags:
- Company
- Healthcare
- Pharmacy
- Pharmacy Benefit Management
- Prescription Drugs
- Employee Benefits
- Claims
- Insurance
- Health Tech
website: https://smithrx.com/
---

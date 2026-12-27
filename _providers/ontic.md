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
  url: https://ontic.co/resources/type/article/
- group: company
  title: ''
  type: BlogRSS
  url: https://ontic.co/feed/
- group: company
  title: ''
  type: Website
  url: https://ontic.co
- group: commercial
  title: ''
  type: Pricing
  url: https://ontic.co/pricing
- group: start
  title: ''
  type: Login
  url: https://app.ontic.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ontic.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ontic.co/legal/client-and-prospect-privacy-notice
- group: auth
  title: ''
  type: TrustCenter
  url: https://ontic.co/company/trust-and-security
- group: auth
  title: ''
  type: Compliance
  url: https://ontic.co/company/trust-and-security
- group: auth
  title: ''
  type: Security
  url: https://ontic.co/legal/vulnerability-disclosure-program/
- group: auth
  href: https://artifacts.apis.io/ontic/security/ontic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ontic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ontic/security/ontic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontic-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ontic/conformance/ontic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontic-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/ontic/terms/ontic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ontic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ontic/compliance/ontic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ontic-compliance.yml
- group: other
  href: https://artifacts.apis.io/ontic/eligibility/ontic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ontic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ontic/data-license/ontic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ontic-data-license.yml
created: '2026-07-17'
description: Ontic is a corporate and physical security management software company based in Austin, Texas, that unifies protective intelligence, executive protection, incident management, threat intelligence, corporate investigations, and Global Security Operations Center (GSOC) workflows into a single "Connected Intelligence" platform. Its software helps enterprise and government security teams detect threats earlier, coordinate response, run behavioral threat assessments and case management, and demonstrate measurable impact. Ontic serves Fortune 500 companies and federal agencies across government, healthcare, retail, manufacturing, financial services, pharma/biotech, tech/telecom, and media, and holds FedRAMP Moderate Authorization along with SOC 2, ISO 27001, and CSA STAR certifications. The product is delivered as a closed SaaS application (app.ontic.ai); no public developer API is currently published. Backed by Felicis.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ontic.png
layout: provider
modified: '2026-10-06'
name: Ontic
nav: Providers
network: true
overview: 'Ontic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Physical Security, Protective Intelligence, and Threat Intelligence.


  Ontic''s developer surface includes engineering blog, pricing, and 15 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ontic/ontic-2026-08-07T190429.png
security:
- kind: domain-security
  name: Ontic Domain Security
  slug: ontic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ontic Vulnerability Disclosure
  slug: ontic-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Ontic Trust Center
  slug: ontic-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR Level 1, FedRAMP Moderate, HIPAA, HITECH, GDPR, CCPA, CyberVadis Gold
slug: ontic
tags:
- Company
- Security
- Physical Security
- Protective Intelligence
- Threat Intelligence
- Executive Protection
- Incident Management
- Corporate Investigations
- GSOC
- Risk Management
website: https://ontic.co
---

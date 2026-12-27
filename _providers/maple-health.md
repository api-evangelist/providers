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
  href: https://artifacts.apis.io/maple-health/security/maple-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maple-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maple-health/security/maple-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maple-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maple-health/security/maple-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maple-health-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getmaple.ca/security/
- group: agent
  href: https://artifacts.apis.io/maple-health/well-known/maple-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maple-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/maple-health/well-known/maple-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maple-health-security.txt
- group: agent
  href: https://artifacts.apis.io/maple-health/llms/maple-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maple-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.getmaple.ca/
- group: company
  title: ''
  type: Blog
  url: https://www.getmaple.ca/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getmaple.ca/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.getmaple.ca/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getmaple
- group: operate
  title: ''
  type: Support
  url: https://www.getmaple.ca/contact/
- group: auth
  title: ''
  type: Security
  url: https://www.getmaple.ca/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmaple.ca/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmaple.ca/privacy/
- group: commercial
  href: https://artifacts.apis.io/maple-health/terms/maple-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maple-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maple-health/privacy/maple-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maple-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maple-health/compliance/maple-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maple-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/maple-health/eligibility/maple-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maple-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maple-health/ai-preferences/maple-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maple-health-ai-preferences.yml
created: '2026-07-24'
description: Maple is a Canadian virtual-care company (getmaple.ca) headquartered in Toronto that connects patients across every Canadian province to Canadian-licensed doctors and nurse practitioners for on-demand and scheduled telehealth. Its consumer membership and B2B programs cover same-day acute care, paediatrics, mental health therapy and psychiatry, specialist consultations, chronic-condition management, prescriptions with pickup or delivery, lab requisitions, and medical notes, delivered through iOS, Android, and web apps. Maple sells to individuals and to employers, insurers, and health systems (clients include Air Canada, Blue Cross, Rogers, and Green Shield) via custom care programs rather than a self-serve technical platform. As of this review Maple publishes NO public developer portal, REST API, or HL7 FHIR endpoint; there is no documented CapabilityStatement or SMART-on-FHIR configuration. Its interoperability posture is enterprise/partner-gated, and its security program is
  SOC 2 Type II and ISO 27001 aligned with a responsible-disclosure channel at security@getmaple.ca.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Maple
nav: Providers
network: true
overview: 'Maple is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Canada, Telehealth, Virtual Care, and Digital Health.


  Maple''s developer surface includes engineering blog, pricing, support, and 18 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    base: 22.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maple-health/maple-health-2026-07-25T230125.png
security:
- kind: domain-security
  name: Maple Domain Security
  slug: maple-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Maple Vulnerability Disclosure
  slug: maple-health-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Maple Trust Center
  slug: maple-health-trust-center
  summary_line: SOC 2, SOC 2 Type II, ISO 27001
slug: maple-health
tags:
- Healthcare
- Canada
- Telehealth
- Virtual Care
- Digital Health
- Mental Health
- e-Prescribing
- Remote Care
website: https://www.getmaple.ca/
---

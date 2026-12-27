---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tandem-health/plans/tandem-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tandem-health-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.tandemhealth.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://tandemhealth.ai/product/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.tandemhealth.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.tandemhealth.ai/login
- group: operate
  title: ''
  type: Support
  url: https://intercom-help.eu/tandem-eu/en/
- group: company
  title: ''
  type: Blog
  url: https://tandemhealth.ai/resources/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tandemhealth.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tandemhealth.ai/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tandemhealth
- group: operate
  title: ''
  type: ChangeLog
  url: https://tandemhealth.ai/resources/release-notes
- group: operate
  href: https://artifacts.apis.io/tandem-health/changelog/tandem-health-changelog.yml
  title: Product changelog (captured)
  type: ChangeLog
  url: changelog/tandem-health-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tandemhealth.ai/product/data-security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tandemhealth.ai/
- group: auth
  href: https://artifacts.apis.io/tandem-health/security/tandem-health-trust-center.yml
  title: Trust center certifications (captured)
  type: TrustCenter
  url: security/tandem-health-trust-center.yml
- group: design
  href: https://artifacts.apis.io/tandem-health/conformance/tandem-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tandem-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tandem-health/security/tandem-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tandem-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tandem-health/privacy/tandem-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tandem-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tandem-health/compliance/tandem-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tandem-health-compliance.yml
created: '2026-07-17'
description: Tandem Health is a European regulated clinical-AI company whose ambient assistant helps clinicians prepare, document, and follow up on patient visits. Its AI Scribe turns a consultation into a structured medical note, a Coding Assistant suggests diagnosis/procedure codes, and Clinical Decision Support (Ask Tandem) answers clinical questions during the visit with citations from NICE and national/local guidelines. The products are CE marked under EU MDR as Class IIa medical devices, support 50+ specialties, and are used by 5,000+ care organisations across Europe with one-click note transfer to 100+ medical record systems. Tandem Health is backed by Northzone. This API Evangelist profile tracks the company; Tandem Health publishes no public developer API.
image: https://framerusercontent.com/assets/zDZ1J3a77DOxPCcSXT4dsOmgU0.png
layout: provider
modified: '2026-07-21'
name: Tandem Health
nav: Providers
network: true
overview: 'Tandem Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical Documentation, and Ambient AI.


  Tandem Health''s developer surface includes pricing, signup flow, support, engineering blog, changelog, and 14 more developer resources.'
plans:
- name: Tandem Health Plans Pricing
  plan_count: 3
  slug: tandem-health-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 23.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tandem-health/tandem-health-2026-09-02T162518.png
security:
- kind: domain-security
  name: Tandem Health Domain Security
  slug: tandem-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tandem Health Trust Center
  slug: tandem-health-trust-center
  summary_line: CE Marked (EU MDR), MDR Class IIa, ISO 13485, ISO 14001, ISO 27001, ISO 42001, GDPR, NEN 7510, NHS Compliant, UK Cyber Essentials Plus, LVV Class A
slug: tandem-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical Documentation
- Ambient AI
- Medical Scribe
- Clinical Decision Support
- Europe
website: https://www.tandemhealth.ai
---

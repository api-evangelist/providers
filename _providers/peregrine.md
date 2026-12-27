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
  url: https://peregrine.io/newsroom
- group: company
  title: ''
  type: Website
  url: https://peregrine.io
- group: start
  title: ''
  type: Login
  url: https://app.peregrine.io/
- group: start
  title: ''
  type: SignUp
  url: https://peregrine.io/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peregrine.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peregrine.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://peregrine.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peregrine-io
- group: auth
  href: https://artifacts.apis.io/peregrine/security/peregrine-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/peregrine-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.peregrine.io/
- group: auth
  title: ''
  type: Security
  url: https://peregrine.io/security
- group: auth
  href: https://artifacts.apis.io/peregrine/security/peregrine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peregrine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peregrine/security/peregrine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peregrine-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/peregrine/terms/peregrine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peregrine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peregrine/privacy/peregrine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peregrine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peregrine/compliance/peregrine-compliance.yml
  title: ''
  type: Attestations
  url: compliance/peregrine-compliance.yml
- group: other
  href: https://artifacts.apis.io/peregrine/eligibility/peregrine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peregrine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peregrine/ai-preferences/peregrine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peregrine-ai-preferences.yml
created: '2026-07-17'
description: Peregrine Technologies is a public-safety operational-intelligence platform that unifies fragmented data sources into actionable context for law enforcement, corrections, fire-rescue, EMS, emergency management, and 911 agencies. Its full-stack platform pairs Peregrine Foundation for data integration with Peregrine AI for analysis, surfacing connections across otherwise disconnected datasets to speed decision-making and situational awareness. FedRAMP High authorized and operating within AWS GovCloud, it is used by agencies including the Atlanta, Miami, and Edmonton police departments and Ada County Paramedics. The product is delivered as a login-gated enterprise/government SaaS with no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peregrine.png
layout: provider
modified: '2026-10-06'
name: Peregrine
nav: Providers
network: true
overview: 'Peregrine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Public Safety, Law Enforcement, and Government.


  Peregrine''s developer surface includes engineering blog, signup flow, support, and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.21
      facet: regulatory
      mean: 13.3
      score: 21.4
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peregrine/peregrine-2026-09-02T151043.png
security:
- kind: domain-security
  name: Peregrine Domain Security
  slug: peregrine-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Peregrine Vulnerability Disclosure
  slug: peregrine-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Peregrine Trust Center
  slug: peregrine-trust-center
  summary_line: FedRAMP High, SOC 2 Type II, ISO 27001, HIPAA, HITRUST, CJIS, FIPS 140-3
slug: peregrine
tags:
- Company
- Infrastructure
- Public Safety
- Law Enforcement
- Government
- Data Integration
- Artificial Intelligence
- Situational Awareness
- Emergency Response
website: https://peregrine.io
---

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
- group: auth
  href: https://artifacts.apis.io/judi-health/security/judi-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/judi-health-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.judi.health/security
- group: auth
  href: https://artifacts.apis.io/judi-health/security/judi-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/judi-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/judi-health/security/judi-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/judi-health-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.judi.health/
- group: company
  title: ''
  type: Blog
  url: https://www.judi.health/insights
- group: operate
  title: ''
  type: Support
  url: https://www.judi.health/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capitalrx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.judi.health/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.judi.health/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.judi.health/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/judi-health/
- group: commercial
  href: https://artifacts.apis.io/judi-health/terms/judi-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/judi-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/judi-health/privacy/judi-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/judi-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/judi-health/compliance/judi-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/judi-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/judi-health/eligibility/judi-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/judi-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/judi-health/ai-preferences/judi-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/judi-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/judi-health/data-license/judi-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/judi-health-data-license.yml
created: '2026-07-17'
description: Judi Health (formerly Capital Rx) is a healthcare technology company delivering unified pharmacy and medical benefit administration. Its platform, Judi, is a modern claims and benefits processing system (a Core Administrative Processing System / CAPS) that self-funded employers, unions, health plans, third-party administrators (TPAs), brokers, and health systems use to run transparent, pass-through pharmacy benefit management (Judi Rx), integrated health benefit administration (Judi Care), care navigation, level-funded pharmacy benefits, a Medicare prescription payment plan, and white-label discount cards. Judi Cloud licenses the underlying platform to other administrators. In 2026 the company rebranded from Capital Rx to Judi Health following a $400M funding round to accelerate its AI-powered health benefits platform, and its PBM business surpassed five million contracted lives. Judi Health does not currently publish a public developer API, SDK, or API reference; this profile
  captures the company identity, web properties, and security/trust posture.
image: https://cdn.prod.website-files.com/689c6d04eb7c3dec35bc6b3d/693c319a7ec6e63c1220f04d_Judi-Health_Gradient.png
layout: provider
modified: '2026-07-19'
name: Judi Health
nav: Providers
network: true
overview: 'Judi Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy Benefits, PBM, and Health Benefits.


  Judi Health''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    base: 17.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/judi-health/judi-health-2026-07-25T223300.png
security:
- kind: domain-security
  name: Judi Health Domain Security
  slug: judi-health-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Judi Health Vulnerability Disclosure
  slug: judi-health-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Judi Health Trust Center
  slug: judi-health-trust-center
  summary_line: NIST 800-53
slug: judi-health
tags:
- Company
- Healthcare
- Pharmacy Benefits
- PBM
- Health Benefits
- Benefits Administration
- Health Tech
- Medicare
- Insurance
website: https://www.judi.health/
---

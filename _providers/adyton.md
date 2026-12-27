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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.adyton.com/
- group: company
  title: ''
  type: Blog
  url: https://www.adyton.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.adyton.com/en/
- group: start
  title: ''
  type: Login
  url: https://web.app.adytonpbc.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.termly.io/policy-viewer/policy.html?policyUUID=d6e2cf66-4cb9-4378-a1f3-08ac3f5334a8
- group: auth
  title: ''
  type: Compliance
  url: https://www.adyton.com/resources/security
- group: design
  href: https://artifacts.apis.io/adyton/conformance/adyton-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adyton-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adyton/authentication/adyton-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adyton-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adyton/security/adyton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adyton-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/adyton/terms/adyton-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adyton-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adyton/compliance/adyton-compliance.yml
  title: ''
  type: Attestations
  url: compliance/adyton-compliance.yml
- group: other
  href: https://artifacts.apis.io/adyton/eligibility/adyton-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adyton-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adyton/ai-preferences/adyton-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adyton-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adyton/data-license/adyton-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adyton-data-license.yml
created: '2026-07-17'
description: Adyton (Adyton PBC) is a veteran-founded defense technology company building secure, mobile-first, zero-trust software for the U.S. military and defense enterprises. Founded in 2019 by Special Forces veterans James Boyd and JJ Wilson, Adyton delivers the Adyton Operations Kit (AOK) — a mobile productivity suite whose modules include Mustr (real-time personnel accountability and muster), Log-E (distributed logistics and equipment/hand-receipt tracking), and Skeds (planning and scheduling) — plus the Atlas edge platform for disconnected, denied, disrupted, and intermittent (DDIL) environments. The platform is engineered for IL5/IL6, FIPS 140-2 Level 3 encryption, FedRAMP+ and NIST 800-53r5 controls, runs on AWS GovCloud, and supports CAC/PIV, WebAuthn/FIDO2, and OAuth2 authentication. Added to the API Evangelist network as a portfolio company of Initialized Capital and Kindred Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adyton.png
layout: provider
modified: '2026-07-17'
name: Adyton
nav: Providers
network: true
overview: 'Adyton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Defense, Zero Trust, and Mobile.


  Adyton''s developer surface includes engineering blog, support, authentication, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 13.3
      score: 23.0
      weight: 0.15
    base: 18.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 20.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adyton/adyton-2026-07-25T181712.png
security:
- kind: authentication
  name: Adyton Authentication
  slug: adyton-authentication
  summary_line: smartcard/webauthn/oauth2/mutualTLS/sso · 6 schemes
- kind: domain-security
  name: Adyton Domain Security
  slug: adyton-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: adyton
tags:
- Company
- Enterprise Saas
- Defense
- Zero Trust
- Mobile
- Security
- Personnel Accountability
- Logistics
- GovTech
website: https://www.adyton.com/
---

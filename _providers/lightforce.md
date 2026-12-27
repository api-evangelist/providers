---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The public OpenID Connect / OAuth 2.0 identity surface that fronts the LightForce Doctor Portal. Published as a live OIDC discovery document at id.lightforceortho.com/.well-known/openid-configuration,
  name: LightForce Identity (OpenID Connect)
  slug: identity
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://lf.co
- group: operate
  title: ''
  type: Support
  url: https://kb.lightforceortho.com/en/
- group: company
  title: ''
  type: Blog
  url: https://lf.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightforceortho
- group: start
  title: ''
  type: SignUp
  url: https://lf.co/doctors/get-started
- group: start
  title: ''
  type: Login
  url: https://id.lightforceortho.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lf.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lf.co/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://lf.co/legal/hipaa
- group: agent
  href: https://artifacts.apis.io/lightforce/well-known/lightforce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightforce-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lightforce/authentication/lightforce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightforce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lightforce/scopes/lightforce-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lightforce-scopes.yml
- group: design
  href: https://artifacts.apis.io/lightforce/conformance/lightforce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightforce-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lightforce/security/lightforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightforce-domain-security.yml
- group: design
  href: https://artifacts.apis.io/lightforce/conventions/lightforce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightforce-conventions.yml
- group: agent
  href: https://artifacts.apis.io/lightforce/llms/lightforce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightforce-llms.txt
- group: build
  href: https://artifacts.apis.io/lightforce/packages/lightforce-packages.yml
  title: ''
  type: Packages
  url: packages/lightforce-packages.yml
- group: commercial
  href: https://artifacts.apis.io/lightforce/terms/lightforce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lightforce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lightforce/privacy/lightforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightforce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lightforce/compliance/lightforce-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lightforce-compliance.yml
- group: other
  href: https://artifacts.apis.io/lightforce/eligibility/lightforce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lightforce-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lightforce/data-license/lightforce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lightforce-data-license.yml
created: '2026-07-17'
description: 'LightForce Orthodontics, Inc. is a Boston-area medical device and digital manufacturing company that produces "generative braces" — fully customized, 3D-printed orthodontic brackets and indirect bonding trays generated from each patient''s own tooth anatomy and the treating orthodontist''s digital treatment plan. Doctors submit intraoral scans and treatment plans through the LightForce Doctor Portal, LightForce designs and 3D-prints patient-specific LightBracket ceramic and metal appliances, and ships custom IDB trays back to the practice. The company operates as a HIPAA-covered digital workflow: no public developer API or developer portal is published, but the Doctor Portal is fronted by a public OpenID Connect identity surface at id.lightforceortho.com. Backed by Matrix Partners, Kleiner Perkins, and others.'
image: https://cdn.prod.website-files.com/69aec45d4fb611242f119860/69e28a19a4f73f9aaab7e1f9_fav-lightforce%20256.png
layout: provider
modified: '2026-07-19'
name: Lightforce
nav: Providers
network: true
overview: 'Lightforce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Orthodontics, Dentistry, and Medical Devices.


  Lightforce''s developer surface includes support, engineering blog, signup flow, authentication, and 18 more developer resources.'
random_paper: 23
scopes:
- name: Lightforce Scopes
  scope_count: 14
  slug: lightforce-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 12.1
      score: 26.3
      weight: 0.15
    base: 24.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.2
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 26.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightforce/lightforce-2026-07-25T225116.png
security:
- kind: authentication
  name: Lightforce Authentication
  slug: lightforce-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Lightforce Domain Security
  slug: lightforce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lightforce
tags:
- Company
- Health Tech
- Orthodontics
- Dentistry
- Medical Devices
- 3D Printing
- Digital Manufacturing
- Identity
- Healthcare
- Dental
- Manufacturing
website: https://lf.co
---

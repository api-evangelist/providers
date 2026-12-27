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
  type: BlogRSS
  url: https://www.hqo.com/feed/
- group: auth
  href: https://artifacts.apis.io/hqo/security/hqo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hqo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hqo/security/hqo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hqo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hqo.com/
- group: operate
  title: ''
  type: Support
  url: https://helphub.hqo.com/help/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helphub.hqo.com/help/hqo-support
- group: docs
  title: ''
  type: Documentation
  url: https://helphub.hqo.com/help/integrations-technology
- group: company
  title: ''
  type: Blog
  url: https://www.hqo.com/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hqo.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hqo.com/legal/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.hqo.com/trust-and-security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.hqo.com/trust-and-security/
- group: design
  href: https://artifacts.apis.io/hqo/conformance/hqo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hqo-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hqo.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/hqo/well-known/hqo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hqo-security.txt
- group: agent
  href: https://artifacts.apis.io/hqo/well-known/hqo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hqo-well-known.yml
- group: design
  href: https://artifacts.apis.io/hqo/lifecycle/hqo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hqo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/hqo/llms/hqo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hqo-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HqOapp
- group: start
  title: ''
  type: SignUp
  url: https://www.hqo.com/demo/
- group: commercial
  href: https://artifacts.apis.io/hqo/terms/hqo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hqo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hqo/privacy/hqo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hqo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hqo/compliance/hqo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hqo-compliance.yml
created: '2026-07-17'
description: HqO is a Boston-based proptech company whose Real Estate Experience (REX) Platform helps commercial real estate owners, operators, and asset managers bridge the "experience gap" for the tenants and employees who occupy their buildings. The platform spans six integrated suites — Intelligence, Experience, Tenant, Operations, Leasing, and Vendor — covering AI-powered portfolio analytics, mobile tenant apps, amenity and space booking, access control, a cloud building management system, leasing engagement, and vendor management. HqO manages more than 150 million square feet of real estate for landlords such as JLL, Hines, Vornado, Gecina, and Alexandria Real Estate. Programmatic integration is available through APIs and SDKs offered under an Enterprise Development engagement rather than a self-serve public developer portal; the platform also supports SSO (SAML), webview, deep-link, and native integrations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hqo.png
layout: provider
modified: '2026-10-06'
name: HqO
nav: Providers
network: true
overview: 'HqO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Commercial Real Estate, Workplace Experience, and Tenant Experience.


  HqO''s developer surface includes support, documentation, engineering blog, signup flow, and 19 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 22.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 3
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
screenshot: https://apis.io/screenshots/hqo/hqo-2026-07-25T221543.png
security:
- kind: domain-security
  name: HqO Domain Security
  slug: hqo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HqO Vulnerability Disclosure
  slug: hqo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: HqO Trust Center
  slug: hqo-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, CSA STAR Level 1, GDPR, CCPA, PIPEDA, EU-U.S. Data Privacy Framework
slug: hqo
tags:
- Company
- PropTech
- Commercial Real Estate
- Workplace Experience
- Tenant Experience
- Real Estate Technology
- Building Management
- Property Management
website: https://www.hqo.com/
---

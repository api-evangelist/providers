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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Advertised on the PermitPortal homepage: "Bring the record into your own pipeline tools and models. Scores, votes, ordinances, hearings, and schedule impacts, as an API." No public reference, base URL'
  name: PermitPortal Data API
  slug: data-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Compliance
  url: https://permitportalapp.com/security
- group: auth
  href: https://artifacts.apis.io/permitportal/security/permitportal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/permitportal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/permitportal/well-known/permitportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/permitportal-security.txt
- group: agent
  href: https://artifacts.apis.io/permitportal/well-known/permitportal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/permitportal-well-known.yml
- group: other
  href: https://artifacts.apis.io/permitportal/hosts/permitportal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/permitportal-hosts.yml
- group: other
  href: https://artifacts.apis.io/permitportal/vendors/permitportal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/permitportal-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://permitportalapp.com/security
- group: auth
  href: https://artifacts.apis.io/permitportal/security/permitportal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/permitportal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/permitportal/security/permitportal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/permitportal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://permitportalapp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://permitportalapp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://permitportalapp.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://permitportalapp.com/request
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/permitportal
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://permitportalapp.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://permitportalapp.com/security
- group: other
  title: ''
  type: ExitAssistance
  url: https://permitportalapp.com/privacy
created: '2026-12-23'
description: PermitPortal (PermitPortal, Inc., San Francisco, Y Combinator-backed) is applied AI for land development and government affairs. It helps data center, industrial and energy development teams and utilities find viable sites, de-risk entitlement and stay on permit schedule, with agents that read governing-body agendas, minutes, ordinances and votes nightly. It advertises a Data API exposing jurisdiction scores, ordinances and moratoriums, hearings and events, and schedule impacts, but publishes no public API documentation; access is by demo or request.
image: https://permitportalapp.com/og-image.png
layout: provider
modified: '2026-12-23'
name: PermitPortal
nav: Providers
network: true
overview: 'PermitPortal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Land Development, Permitting, Government Affairs, and Site Selection.


  PermitPortal''s developer surface includes signup flow and 16 more developer resources.'
plans:
- name: PermitPortal Plans Pricing
  plan_count: 0
  slug: permitportal-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: PermitPortal Rate Limits
  slug: permitportal-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.51
      facet: regulatory
      mean: 13.2
      score: 29.9
      weight: 0.15
    base: 16.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PermitPortal Domain Security
  slug: permitportal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PermitPortal Vulnerability Disclosure
  slug: permitportal-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PermitPortal Trust Center
  slug: permitportal-trust-center
  summary_line: SOC 2 Type II
slug: permitportal
tags:
- Company
- Land Development
- Permitting
- Government Affairs
- Site Selection
- Artificial Intelligence
- Real Estate
- Energy
website: https://permitportalapp.com/
---

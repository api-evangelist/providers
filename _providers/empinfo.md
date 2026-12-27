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
  href: https://artifacts.apis.io/empinfo/well-known/empinfo-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/empinfo-www-security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://empinfo.com/security/
- group: design
  href: https://artifacts.apis.io/empinfo/conformance/empinfo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/empinfo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/empinfo/well-known/empinfo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/empinfo-security.txt
- group: auth
  href: https://artifacts.apis.io/empinfo/well-known/empinfo-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/empinfo-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/empinfo/well-known/empinfo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/empinfo-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://empinfo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.empinfo.com/
- group: auth
  title: ''
  type: Security
  url: https://empinfo.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://empinfo.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://empinfo.com/news/
- group: start
  title: ''
  type: Login
  url: https://www.empinfo.com/EmpInfoWeb/app/login/request
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.empinfo.com/
- group: auth
  href: https://artifacts.apis.io/empinfo/security/empinfo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/empinfo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/empinfo/security/empinfo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/empinfo-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/empinfo/hosts/empinfo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/empinfo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/empinfo/security/empinfo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empinfo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://empinfo.com
coverage:
  checked: '2026-12-18'
  detail: The EmpInfo portal provides human‑readable documentation but no machine‑readable OpenAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://portal.empinfo.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: EmpInfo provides an automated employment and income verification platform designed for use cases such as home buying, job applications, financial aid requests, and public assistance programs. Their service integrates with lenders, employers, and government agencies to quickly confirm a person’s employment status and income history through secure API endpoints. The company emphasizes data security, compliance with privacy regulations, and fast turnaround times, aiming to streamline verification processes for both consumers and institutions.
image: https://www.empinfo.com/wp-content/uploads/2020/05/verifier-300x298.png
layout: provider
modified: '2026-12-01'
name: Empinfo
nav: Providers
network: true
overview: 'Empinfo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employment Verification, Fintech, and Data Security.


  Empinfo''s developer surface includes support and 17 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 18.8
      score: 39.6
      weight: 0.15
    base: 19.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 9.5
  previous_composite: 22.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 39.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Empinfo Domain Security
  slug: empinfo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Empinfo Vulnerability Disclosure
  slug: empinfo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Empinfo Trust Center
  slug: empinfo-trust-center
  summary_line: SOC 2, GDPR
slug: empinfo
tags:
- Company
- Employment Verification
- Fintech
- Data Security
website: https://empinfo.com
---

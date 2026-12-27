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
api_count: 1
apis:
- description: Benepass provides employee benefits platform but no public developer documentation was found.
  name: Benepass API
  slug: benepass-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.benepass.com/
- group: auth
  href: https://artifacts.apis.io/benepass-com/security/benepass-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/benepass-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/benepass-com/well-known/benepass-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/benepass-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/benepass-com/well-known/benepass-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/benepass-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/benepass-com/well-known/benepass-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/benepass-com-security.txt
- group: agent
  href: https://artifacts.apis.io/benepass-com/well-known/benepass-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benepass-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/benepass-com/hosts/benepass-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benepass-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/benepass-com/vendors/benepass-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benepass-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://benepass.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.benepass.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://benepass.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://benepass.com/team/esme-lutz
- group: company
  title: ''
  type: Blog
  url: https://benepass.com/blog
- group: auth
  href: https://artifacts.apis.io/benepass-com/security/benepass-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/benepass-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/benepass-com/security/benepass-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/benepass-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/benepass-com/security/benepass-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benepass-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.benepass.com
coverage:
  checked: '2026-12-10'
  detail: No public machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was discovered despite available documentation pages.
  evidence:
  - status: 0
    url: https://api.benepass.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Benepass provides a unified platform for employee benefits, allowing companies to fund, track, and pay for pre‑tax and lifestyle perks globally. The service streamlines benefit administration, offering a single dashboard for managing health, wellness, transportation, and other employee incentives, aiming to improve satisfaction and simplify payroll integration.
image: https://cdn.prod.website-files.com/6a9890af622d7065ea2ac424/6ac96956c409f66922d39b4b_benepass-weblicp.webp
layout: provider
modified: '2026-12-10'
name: Benepass
nav: Providers
network: true
overview: 'Benepass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benefits, Payroll, Employee, and Platform.


  Benepass'' developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 18.8
      score: 27.6
      weight: 0.15
    base: 15.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Benepass Domain Security
  slug: benepass-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Benepass Vulnerability Disclosure
  slug: benepass-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Benepass Trust Center
  slug: benepass-com-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: benepass-com
tags:
- Company
- Benefits
- Payroll
- Employee
- Platform
website: https://www.benepass.com
---

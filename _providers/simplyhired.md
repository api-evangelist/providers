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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.indeed.com/security/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/simplyhired/security/simplyhired-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simplyhired-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simplyhired/well-known/simplyhired-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplyhired-security.txt
- group: auth
  href: https://artifacts.apis.io/simplyhired/well-known/simplyhired-hrtechprivacy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplyhired-hrtechprivacy-security.txt
- group: agent
  href: https://artifacts.apis.io/simplyhired/well-known/simplyhired-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplyhired-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplyhired/hosts/simplyhired-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplyhired-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplyhired/vendors/simplyhired-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simplyhired-vendors.yml
- group: auth
  href: https://artifacts.apis.io/simplyhired/security/simplyhired-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplyhired-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simplyhired.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.simplyhired.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simplyhired.com/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hrtechprivacy.com/brands/simplyhired
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.simplyhired.com/about/ccpa
coverage:
  checked: '2026-12-24'
  detail: SimplyHired's own site (help center, brand facts, footer, legal and accessibility pages) links no developer portal, API reference or machine-readable contract, /api and /openapi.json return 404, and its legacy /c/jobs-api/ path is robots-disallowed and was not probed; its legal, privacy and security programs are shared with parent-affiliate Indeed.
  evidence:
  - status: 200
    url: https://www.simplyhired.com/help
  - status: 200
    url: https://www.simplyhired.com/brand-facts
  - status: 404
    url: https://www.simplyhired.com/api
  - status: 404
    url: https://www.simplyhired.com/openapi.json
  - status: 200
    url: https://www.simplyhired.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: SimplyHired is an online job search engine, owned by Recruit Holdings and operated alongside Indeed, that aggregates listings from company career pages, job boards and recruitment agencies and lets job seekers search, filter and apply for free, while employers can post jobs or sponsor listings. It runs job search sites in many countries and languages. SimplyHired publishes no public developer program, API reference or machine-readable contract on its own site today; its legal, privacy and security programs are shared with Indeed.
layout: provider
modified: '2026-12-24'
name: SimplyHired
nav: Providers
network: true
overview: SimplyHired is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Job Search, Recruiting, and Human Resources.
random_paper: 34
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 18.8
      score: 25.6
      weight: 0.15
    base: 11.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SimplyHired Domain Security
  slug: simplyhired-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SimplyHired Vulnerability Disclosure
  slug: simplyhired-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: simplyhired
tags:
- Company
- Job
- Job Search
- Recruiting
- Human Resources
- Employment
website: https://www.simplyhired.com/
---

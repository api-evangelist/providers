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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.pharming.com/security-policy
- group: auth
  href: https://artifacts.apis.io/pharming-group/well-known/pharming-group-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pharming-group-security.txt
- group: agent
  href: https://artifacts.apis.io/pharming-group/well-known/pharming-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pharming-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/pharming-group/hosts/pharming-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pharming-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/pharming-group/vendors/pharming-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pharming-group-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pharming.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.pharming.com/our-news/sign-up-for-pharming-s-egm-2020-webinar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pharming.com/privacy-center
- group: auth
  href: https://artifacts.apis.io/pharming-group/security/pharming-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pharming-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pharming-group/security/pharming-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharming-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pharming.com/
- group: commercial
  href: https://artifacts.apis.io/pharming-group/terms/pharming-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pharming-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pharming-group/eligibility/pharming-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pharming-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pharming-group/data-license/pharming-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pharming-group-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.pharming.com/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Pharming Group is a biotechnology company focused on developing innovative RNA‑based therapeutics and vaccines. Founded in 2003, the firm leverages cutting‑edge mRNA technology to create treatments for rare genetic diseases and infectious diseases. With a portfolio that includes several pre‑clinical programs and partnerships with major pharmaceutical players, Pharming Group aims to transform the landscape of precision medicine through scalable, safe, and effective RNA solutions. The company operates globally, with research facilities in the United States and Europe, and maintains a strong commitment to scientific excellence and patient‑centric innovation.
layout: provider
modified: '2026-10-23'
name: Pharming Group
nav: Providers
network: true
overview: 'Pharming Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, RNA Therapeutics, Pharma, and Innovation.


  Pharming Group''s developer surface includes signup flow and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pharming-group/pharming-group-2026-11-03T141149.png
security:
- kind: domain-security
  name: Pharming Group Domain Security
  slug: pharming-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pharming Group Vulnerability Disclosure
  slug: pharming-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pharming-group
tags:
- Company
- Biotechnology
- RNA Therapeutics
- Pharma
- Innovation
website: https://www.pharming.com/
---

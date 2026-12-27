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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mpowerfinancing/llms/mpowerfinancing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mpowerfinancing-llms.txt
- group: agent
  href: https://artifacts.apis.io/mpowerfinancing/well-known/mpowerfinancing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mpowerfinancing-well-known.yml
- group: other
  href: https://artifacts.apis.io/mpowerfinancing/hosts/mpowerfinancing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mpowerfinancing-hosts.yml
- group: other
  href: https://artifacts.apis.io/mpowerfinancing/vendors/mpowerfinancing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mpowerfinancing-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mpowerfinancing.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.mpowerfinancing.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.mpowerfinancing.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mpowerfinancing.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mpowerfinancing.com/about-us/news
- group: start
  title: ''
  type: Login
  url: https://app.mpowerfinancing.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.mpowerfinancing.com/blog
- group: auth
  href: https://artifacts.apis.io/mpowerfinancing/security/mpowerfinancing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mpowerfinancing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mpowerfinancing/security/mpowerfinancing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mpowerfinancing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mpowerfinancing.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.mpowerfinancing.com
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: MPOWER Financing is a public benefit corporation founded in 2014 that provides international student loans for studying in the United States and Canada. The company offers flexible, fixed‑rate loans without a cosigner, supports visa documentation, and provides career services. It aims to empower global students by removing financial barriers and has funded thousands of students worldwide.
image: https://www.mpowerfinancing.com/wp-content/uploads/2020/02/MPOWER-Gray-photos-extended.jpg
layout: provider
modified: '2026-12-16'
name: MPOWER Financing
nav: Providers
network: true
overview: 'MPOWER Financing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Student Loans, International Education Financing, Fintech, and No Cosigner Loans.


  MPOWER Financing''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 18.4
      score: 26.9
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MPOWER Financing Domain Security
  slug: mpowerfinancing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MPOWER Financing Vulnerability Disclosure
  slug: mpowerfinancing-vulnerability-disclosure
  summary_line: no policy recorded
slug: mpowerfinancing
tags:
- Student Loans
- International Education Financing
- Fintech
- No Cosigner Loans
website: https://www.mpowerfinancing.com
---

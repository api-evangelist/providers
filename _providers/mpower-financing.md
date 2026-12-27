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
  href: https://artifacts.apis.io/mpower-financing/security/mpower-financing-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mpower-financing-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/mpower-financing/llms/mpower-financing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mpower-financing-llms.txt
- group: other
  href: https://artifacts.apis.io/mpower-financing/hosts/mpower-financing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mpower-financing-hosts.yml
- group: other
  href: https://artifacts.apis.io/mpower-financing/vendors/mpower-financing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mpower-financing-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mpower-financing/security/mpower-financing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mpower-financing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mpower-financing/security/mpower-financing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mpower-financing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mpowerfinancing.com:443
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mpowerfinancing.com:443
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: MPOWER Financing provides private student loans to international students attending eligible U.S. or Canadian colleges and universities. The loans range from US$2,001 to US$100,000, have fixed rates as low as 9.99% (10.89% APR) with up to a 0.25% discount for automatic payments, and do not require a cosigner or collateral. MPOWER also offers visa support letters, career strategy services, and scholarships.
image: https://www.mpowerfinancing.com/wp-content/uploads/2020/02/MPOWER-Gray-photos-extended.jpg
layout: provider
modified: '2026-12-14'
name: Mpower Financing
nav: Providers
network: true
overview: Mpower Financing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Student Loans, International Education, and Visa Support.
random_paper: 12
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.67
      facet: regulatory
      mean: 18.4
      score: 13.9
      weight: 0.15
    base: 5.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mpower Financing Domain Security
  slug: mpower-financing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mpower Financing Vulnerability Disclosure
  slug: mpower-financing-vulnerability-disclosure
  summary_line: no policy recorded
slug: mpower-financing
tags:
- Student Loans
- International Education
- Visa Support
website: https://mpowerfinancing.com:443
---

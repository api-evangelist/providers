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
- description: Meritize provides private student loan services; the API is referenced on the website but no machine‑readable spec is published.
  name: Meritize API
  slug: meritize-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/meritize/hosts/meritize-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meritize-hosts.yml
- group: other
  href: https://artifacts.apis.io/meritize/vendors/meritize-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meritize-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meritize.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://www.meritize.com/registered-nurse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meritize.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.meritize.com/about/news/
- group: company
  title: ''
  type: Blog
  url: https://www.meritize.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meritize
- group: auth
  href: https://artifacts.apis.io/meritize/security/meritize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meritize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meritize.com/
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.meritize.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Meritize provides private student loans tailored for skills‑based education, enabling learners to finance non‑traditional programs such as coding bootcamps, trade schools, and certification courses. The company offers flexible repayment terms, supports borrowers throughout the loan lifecycle, and maintains compliance with U.S. lending regulations. By focusing on outcomes‑based financing, Meritize helps students acquire market‑ready skills that improve employability and career advancement.
layout: provider
modified: '2026-12-15'
name: Meritize
nav: Providers
network: true
overview: 'Meritize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Education, Loans, and Students.


  Meritize''s developer surface includes signup flow, engineering blog, and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 18.4
      score: 11.6
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meritize Domain Security
  slug: meritize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meritize
tags:
- Company
- Finance
- Education
- Loans
- Students
website: https://www.meritize.com/
---

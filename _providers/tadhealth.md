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
- description: API for the TadHealth platform, referenced on the TadHealth Platform page.
  name: TadHealth Platform API
  slug: tadhealth-platform-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tadhealth/hosts/tadhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tadhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/tadhealth/vendors/tadhealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tadhealth-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tadhealth.com/blog/cybhi-isnt-complicated---your-setup-might-be
- group: auth
  href: https://artifacts.apis.io/tadhealth/security/tadhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tadhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tadhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tadhealth.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tadhealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tadhealth.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.tadhealth.com/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.tadhealth.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: TadHealth provides a school-based Electronic Health Record (EHR) platform designed to simplify mental health care for K‑12 schools and higher‑education institutions. The solution streamlines claims submissions, supports Medicaid and CYBHI programs, and offers tools for scheduling, documentation, billing, and reporting. TadHealth aims to improve student wellbeing by reducing administrative burdens for counselors and providers, while enabling schools to access additional funding and reimbursements through integrated workflows and dedicated support services.
image: https://cdn.prod.website-files.com/6772d3c5b1f528a249f2ada2/68b4b320222964001608a103_TadHealth%20SEO%20image.png
layout: provider
modified: '2026-12-22'
name: TadHealth
nav: Providers
network: true
overview: 'TadHealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Healthcare, Electronic Health Records, and Mental Health.


  TadHealth''s developer surface includes getting-started guide, engineering blog, support, and 6 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TadHealth Domain Security
  slug: tadhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tadhealth
tags:
- Company
- Education
- Healthcare
- Electronic Health Records
- Mental Health
- School
website: https://www.tadhealth.com/
---

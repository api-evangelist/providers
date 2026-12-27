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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for FACTS Management provides information about their platform but does not expose a public API specification.
  name: Facts Management API
  slug: facts-management-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/facts-management/llms/facts-management-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facts-management-llms.txt
- group: agent
  href: https://artifacts.apis.io/facts-management/well-known/facts-management-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facts-management-well-known.yml
- group: other
  href: https://artifacts.apis.io/facts-management/hosts/facts-management-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facts-management-hosts.yml
- group: other
  href: https://artifacts.apis.io/facts-management/vendors/facts-management-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facts-management-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.factsmgt.com/
- group: start
  title: ''
  type: Login
  url: https://factsmgt.com/login/
- group: auth
  href: https://artifacts.apis.io/facts-management/security/facts-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facts-management-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factsmgt.com/
- group: company
  title: ''
  type: Blog
  url: https://factsmgt.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://factsmgt.com/education-solutions/
- group: operate
  title: ''
  type: Support
  url: https://factsmgt.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://factsmgt.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://factsmgt.com/privacy-policy
coverage:
  checked: '2026-11-15'
  detail: Developer portal pages render minimal HTML and provide no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://developers.factsmgt.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: FACTS provides modern solutions for K‑12 schools and families, offering a unified platform that integrates enrollment, student information, billing, payments, and communication. Their Core Intelligence framework turns complex data into clear insights, helping educators focus on student success while families receive transparent support. The platform supports analytics, IRS integration, and partnerships to streamline school operations and improve outcomes.
image: https://factsmgt.com/logo.png
layout: provider
modified: '2026-11-15'
name: FACTS
nav: Providers
network: true
overview: 'FACTS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Software-as-a-Service, School Management, Tuition, and Analytics.


  FACTS''s developer surface includes engineering blog, documentation, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 18.4
      score: 16.3
      weight: 0.15
    base: 17.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FACTS Domain Security
  slug: facts-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: facts-management
tags:
- Education
- Software-as-a-Service
- School Management
- Tuition
- Analytics
website: https://factsmgt.com/
---

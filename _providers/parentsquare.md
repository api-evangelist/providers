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
artifact_total: 1
common:
- group: operate
  title: ''
  type: Support
  url: https://www.parentsquare.com/resources/help-center/
- group: agent
  href: https://artifacts.apis.io/parentsquare/llms/parentsquare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parentsquare-llms.txt
- group: other
  href: https://artifacts.apis.io/parentsquare/hosts/parentsquare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parentsquare-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.parentsquare.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parentsquare.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.parentsquare.com/company/press/
- group: start
  title: ''
  type: Login
  url: https://www.parentsquare.com/signin/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ParentSquare
- group: auth
  href: https://artifacts.apis.io/parentsquare/security/parentsquare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parentsquare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parentsquare.com/
- group: company
  title: ''
  type: Blog
  url: https://www.parentsquare.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parentsquare.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parentsquare.com/terms/
coverage:
  checked: '2026-12-18'
  detail: No public API documentation or machine‑readable contract is available; the site only offers a private SaaS platform for schools.
  evidence:
  - status: 200
    url: https://www.parentsquare.com
  reason: tenant-only
  state: none
created: '2026-12-18'
description: ParentSquare provides a K-12 family engagement platform that enables schools to communicate with families, manage attendance, payments, and website content. The service reaches every family, supporting over 42,000 schools and 22 million students, offering tools for messaging, event notifications, and parental involvement to improve student outcomes and community connection.
layout: provider
modified: '2026-12-18'
name: ParentSquare
nav: Providers
network: true
overview: 'ParentSquare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Family Engagement, K-12 Communication, School Attendance, School Payments, and School Websites.


  ParentSquare''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 18.4
      score: 17.6
      weight: 0.15
    base: 16.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.91
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ParentSquare Domain Security
  slug: parentsquare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: parentsquare
tags:
- Family Engagement
- K-12 Communication
- School Attendance
- School Payments
- School Websites
- Mass Notifications
- Education Technology
website: https://www.parentsquare.com/
---

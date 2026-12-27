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
- group: other
  href: https://artifacts.apis.io/optimhire/vendors/optimhire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optimhire-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.optimhire.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://optimhire.com/d/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://optimhire.com/developers/Search-job
- group: company
  title: ''
  type: Blog
  url: https://blog.optimhire.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.optimhire.com/
- group: other
  href: https://artifacts.apis.io/optimhire/hosts/optimhire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optimhire-hosts.yml
- group: auth
  href: https://artifacts.apis.io/optimhire/security/optimhire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optimhire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optimhire.com
coverage:
  checked: '2026-12-18'
  detail: Developer pages return JavaScript shells requiring a mobile app, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://optimhire.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: OptimHire provides AI‑powered job search tools that automatically apply to matching job listings, build tailored resumes, and offer interview practice and salary negotiation assistance. The platform serves both job seekers and employers, offering features such as an AI Recruiter, executive concierge services, and outplacement support. OptimHire claims to help users secure up to eight times more interviews without manual applications, leveraging a mobile app and web tools to streamline the hiring process.
image: https://optimhire.com/assets/img/developer-share-img.png
layout: provider
modified: '2026-12-17'
name: OptimHire
nav: Providers
network: true
overview: 'OptimHire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Recruiting, Job Search, and Automation.


  OptimHire''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OptimHire Domain Security
  slug: optimhire-domain-security
  summary_line: TLSv1.3 · DMARC
slug: optimhire
tags:
- Company
- Artificial Intelligence
- Recruiting
- Job Search
- Automation
website: https://optimhire.com
---

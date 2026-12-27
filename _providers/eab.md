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
- group: agent
  href: https://artifacts.apis.io/eab/well-known/eab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eab-well-known.yml
- group: other
  href: https://artifacts.apis.io/eab/hosts/eab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eab-hosts.yml
- group: other
  href: https://artifacts.apis.io/eab/vendors/eab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eab-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eab.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eab.com/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eab.com/access/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eab.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://eab.com/about/newsroom/
- group: start
  title: ''
  type: Login
  url: https://eab.com/log-in/
- group: other
  title: ''
  type: Leadership
  url: https://eab.com/about/leadership/
- group: company
  title: ''
  type: Blog
  url: https://eab.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/eab/security/eab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eab.com
coverage:
  checked: '2026-12-13'
  detail: Provider's main site renders content via JavaScript, preventing machine-readable API discovery.
  evidence:
  - status: error
    url: https://api.eab.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: EAB is a leading education technology and research organization that provides data-driven solutions, consulting, and software platforms to colleges, universities, community colleges, graduate programs, and K‑12 districts. Their services include enrollment management, student success tools, data analytics, and AI‑powered insights to help institutions improve recruitment, retention, and overall performance.
image: https://eab.com/wp-content/uploads/2020/10/EAB-Homepage-Featured.png
layout: provider
modified: '2026-12-13'
name: EAB
nav: Providers
network: true
overview: 'EAB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Technology, Research, Higher ED, and Data Analytics.


  EAB''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 18.4
      score: 16.2
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EAB Domain Security
  slug: eab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eab
tags:
- Education
- Technology
- Research
- Higher ED
- Data Analytics
- Company
website: https://eab.com
---

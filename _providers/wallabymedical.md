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
  href: https://artifacts.apis.io/wallabymedical/security/wallabymedical-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wallabymedical-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/wallabymedical/hosts/wallabymedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wallabymedical-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.wallabymedical.com/news/detail-9.html
- group: auth
  href: https://artifacts.apis.io/wallabymedical/security/wallabymedical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wallabymedical-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wallabymedical/security/wallabymedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallabymedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wallabymedical.com/
- group: company
  title: ''
  type: About
  url: https://www.wallabymedical.com/company.html
- group: company
  title: ''
  type: Blog
  url: https://www.wallabymedical.com/news.html
- group: operate
  title: ''
  type: Support
  url: https://www.wallabymedical.com/contact.html
- group: company
  title: ''
  type: Careers
  url: https://www.wallabymedical.com/career.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wallabymedical.com/Privacy.html
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wallabymedical
coverage:
  checked: '2026-12-24'
  detail: Wallaby Medical is a neurovascular device maker whose site (www.wallabymedical.com) links no developer portal, API docs or spec, and /openapi.json and /swagger.json only return a 1.5KB HTML catch-all page.
  evidence:
  - status: 200
    url: https://www.wallabymedical.com/
  - status: 200
    url: https://www.wallabymedical.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wallaby Medical (Wallaby Medical Holding, Inc.) is a neurovascular medical device company established in December 2015 and operating R&D and manufacturing in Shanghai, focused on innovative, clinically validated technologies for treating neurovascular diseases and stroke, including the Avenir Coil System and the Esperance 5F/6F Aspiration Catheter. In April 2022 it acquired phenox GmbH, a German neurointerventional company. The company publishes no public developer API.
image: https://www.wallabymedical.com/statics/myweb/img2/logo.svg
layout: provider
modified: '2026-12-24'
name: Wallaby Medical
nav: Providers
network: true
overview: 'Wallaby Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Neurovascular, Stroke, and Healthcare.


  Wallaby Medical''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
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
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wallaby Medical Domain Security
  slug: wallabymedical-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Wallaby Medical Vulnerability Disclosure
  slug: wallabymedical-vulnerability-disclosure
  summary_line: no policy recorded
slug: wallabymedical
tags:
- Company
- Medical Devices
- Neurovascular
- Stroke
- Healthcare
- Neurointervention
website: https://www.wallabymedical.com/
---

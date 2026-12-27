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
  href: https://artifacts.apis.io/fountayn/llms/fountayn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fountayn-llms.txt
- group: other
  href: https://artifacts.apis.io/fountayn/hosts/fountayn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fountayn-hosts.yml
- group: other
  href: https://artifacts.apis.io/fountayn/vendors/fountayn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fountayn-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datatrak.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.datatrak.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://help.fountayn.com/support/solutions/folders/24000012445
- group: auth
  href: https://artifacts.apis.io/fountayn/security/fountayn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fountayn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fountayn.com/
- group: company
  title: ''
  type: Blog
  url: https://fountayn.squarespace.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.fountayn.com/
coverage:
  checked: '2026-11-09'
  detail: Documentation is served as rendered HTML pages without machine‑readable specifications.
  evidence:
  - status: 200
    url: https://help.fountayn.com/support/home
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Fountayn provides a customizable data platform for clinical trials, offering software solutions such as Electronic Data Capture (EDC), Clinical Trial Management System (CTMS), Imaging, Endpoint Adjudication, Decentralized Clinical Trials (DCT), Randomization and Trial Supply Management (RTSM), and Clinical Trial Design. The platform enables faster, more visible, and controlled trial data collection and management, supporting integration across eTMF, ePRO, and eConsent, and is trusted by life science professionals worldwide.
layout: provider
modified: '2026-11-09'
name: Fountayn
nav: Providers
network: true
overview: 'Fountayn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, EDC, CTMS, and Healthcare.


  Fountayn''s developer surface includes getting-started guide, engineering blog, support, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fountayn/fountayn-2026-12-08T210614.png
security:
- kind: domain-security
  name: Fountayn Domain Security
  slug: fountayn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fountayn
tags:
- Company
- Clinical Trials
- EDC
- CTMS
- Healthcare
website: https://www.fountayn.com/
---

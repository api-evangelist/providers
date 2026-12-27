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
  href: https://artifacts.apis.io/northwestern-edu/llms/northwestern-edu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northwestern-edu-llms.txt
- group: auth
  href: https://artifacts.apis.io/northwestern-edu/well-known/northwestern-edu-insight-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/northwestern-edu-insight-security.txt
- group: agent
  href: https://artifacts.apis.io/northwestern-edu/well-known/northwestern-edu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northwestern-edu-well-known.yml
- group: other
  href: https://artifacts.apis.io/northwestern-edu/hosts/northwestern-edu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/northwestern-edu-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.it.northwestern.edu/support/login/canvas.html
- group: company
  title: ''
  type: Newsroom
  url: https://magazine.northwestern.edu/news/soccer-brothers-nigel-prince-bryant-reese-mayer-wildcat-athletics
- group: docs
  title: ''
  type: Documentation
  url: https://www.northwestern.edu/docs/university-factsheet.pdf
- group: auth
  href: https://artifacts.apis.io/northwestern-edu/security/northwestern-edu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northwestern-edu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.northwestern.edu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northwestern.edu/privacy/
coverage:
  checked: '2026-11-19'
  detail: No public API host or contract discovered for Northwestern University.
  evidence:
  - status: error
    url: https://api.northwestern.edu
  reason: not-a-software-company
  state: none
created: '2026-11-19'
description: Northwestern University is a private research university in Evanston, Illinois, offering undergraduate, graduate, and professional programs across a wide range of disciplines. The university emphasizes interdisciplinary research, global engagement, and innovation, with extensive academic partnerships worldwide. It serves a diverse student body, including a significant international population, and provides numerous resources and initiatives to support community involvement and academic excellence.
image: https://common.northwestern.edu/v8/images/northwestern-thumbnail.jpg
layout: provider
modified: '2026-11-19'
name: Northwestern University
nav: Providers
network: true
overview: 'Northwestern University is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, University, Research, Illinois, and Private.


  Northwestern University''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 18.4
      score: 10.4
      weight: 0.15
    base: 11.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Northwestern University Domain Security
  slug: northwestern-edu-domain-security
  summary_line: TLSv1.2 · DMARC
slug: northwestern-edu
tags:
- Education
- University
- Research
- Illinois
- Private
website: https://www.northwestern.edu/
---

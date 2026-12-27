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
  href: https://artifacts.apis.io/constructor-university-bremen-ggmbh/llms/constructor-university-bremen-ggmbh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/constructor-university-bremen-ggmbh-llms.txt
- group: other
  href: https://artifacts.apis.io/constructor-university-bremen-ggmbh/hosts/constructor-university-bremen-ggmbh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/constructor-university-bremen-ggmbh-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://constructor.university/contact-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://constructor.university/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://constructor.university/news
- group: company
  title: ''
  type: Blog
  url: https://constructor.university/blog
- group: auth
  href: https://artifacts.apis.io/constructor-university-bremen-ggmbh/security/constructor-university-bremen-ggmbh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constructor-university-bremen-ggmbh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.jacobs-university.de/
- group: other
  href: https://artifacts.apis.io/constructor-university-bremen-ggmbh/privacy/constructor-university-bremen-ggmbh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/constructor-university-bremen-ggmbh-privacy-policy.yml
coverage:
  checked: '2026-10-23'
  detail: The university provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://constructor.university/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Constructor University Bremen gGmbH, formerly known as Jacobs University Bremen, is a private, non-profit research university located in Bremen, Germany. It offers interdisciplinary graduate programs in engineering, natural sciences, and social sciences, fostering innovation and entrepreneurship. The university collaborates with industry partners and provides a range of services, including research collaborations, technology transfer, and educational programs. As a member of the API Evangelist network, it aims to expose its digital services and APIs for broader integration and community use.
image: https://constructor.university/sites/default/files/2022-11/header_headerpages_13.jpg
layout: provider
modified: '2026-10-23'
name: Constructor University Bremen gGmbH
nav: Providers
network: true
overview: 'Constructor University Bremen gGmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Research, University, Germany, and Non-Profit.


  Constructor University Bremen gGmbH''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 9.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/constructor-university-bremen-ggmbh/constructor-university-bremen-ggmbh-2026-11-03T125154.png
security:
- kind: domain-security
  name: Constructor University Bremen gGmbH Domain Security
  slug: constructor-university-bremen-ggmbh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: constructor-university-bremen-ggmbh
tags:
- Education
- Research
- University
- Germany
- Non-Profit
- Company
website: http://www.jacobs-university.de/
---

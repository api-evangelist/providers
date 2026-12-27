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
  href: https://artifacts.apis.io/waldenbiosciences/hosts/waldenbiosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waldenbiosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/waldenbiosciences/vendors/waldenbiosciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waldenbiosciences-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://waldenbiosciences.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/waldenbiosciences/security/waldenbiosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waldenbiosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waldenbiosciences.com/
- group: company
  title: ''
  type: About
  url: https://waldenbiosciences.com/about/
- group: operate
  title: ''
  type: Support
  url: https://waldenbiosciences.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://waldenbiosciences.com/news-investors/
- group: company
  title: ''
  type: Careers
  url: https://waldenbiosciences.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/waldenbiosciences/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/waldenbiosciences
coverage:
  checked: '2026-12-24'
  detail: Walden Biosciences is a clinical-stage kidney-disease biotech whose waldenbiosciences.com WordPress site mentions no API, developer docs or webhooks, and spec paths there return 404 while api.waldenbiosciences.com does not resolve.
  evidence:
  - status: 200
    url: https://waldenbiosciences.com/
  - status: 404
    url: https://waldenbiosciences.com/openapi.json
  - status: 404
    url: https://waldenbiosciences.com/swagger.json
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Walden Biosciences is a clinical-stage biotechnology company based in Cambridge, Massachusetts, developing first-in-class, disease-modifying medicines for rare proteinuric chronic kidney diseases (CKD) such as FSGS, IgAN, MN and Alport syndrome. Its lead candidate WAL0921 is a humanized monoclonal antibody that inhibits suPAR/uPAR and is in a Phase 2 clinical study. The company publishes a corporate website only; no public API, developer portal or documentation was found.
image: https://waldenbiosciences.com/wp-content/uploads/2026/10/WB-logo-Color-New-Tag-H.png
layout: provider
modified: '2026-12-24'
name: Walden Biosciences
nav: Providers
network: true
overview: 'Walden Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Nephrology, and Clinical Stage.


  Walden Biosciences'' developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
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
    discoverability: 48.2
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
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Walden Biosciences Domain Security
  slug: waldenbiosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: waldenbiosciences
tags:
- Company
- Biotechnology
- Life Sciences
- Nephrology
- Clinical Stage
- Rare Disease
- Pharmaceuticals
website: https://waldenbiosciences.com/
---

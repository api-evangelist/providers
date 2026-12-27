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
  href: https://artifacts.apis.io/usgimedical/hosts/usgimedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usgimedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/usgimedical/vendors/usgimedical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usgimedical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usgimedical/security/usgimedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usgimedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usgimedical.com/
- group: company
  title: ''
  type: About
  url: https://www.usgimedical.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.usgimedical.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usgimedical.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usgimedical.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usgi-medical/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@USGIMedical
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/usgimedical
created: '2026-12-24'
description: USGI Medical is a medical device manufacturer based in San Clemente, California, that develops endoluminal technologies for incisionless surgery. Its Incisionless Operating Platform includes the TransPort four-channel steerable, shape-lockable overtube and access device and endoluminal suturing tools such as Snowshoe suture anchors, used to approximate soft tissue in minimally invasive gastroenterology procedures. The company publishes no public developer API, documentation or developer portal on its website.
image: https://static1.squarespace.com/static/66fec954fecc1146b842f1d7/t/66fec95dfecc1146b842f2f2/1724005309728/usgi-logo-color-rgb-1000px.jpg?format=1500w
layout: provider
modified: '2026-12-24'
name: USGI Medical
nav: Providers
network: true
overview: 'USGI Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Endoscopy, and Gastroenterology.


  USGI Medical''s developer surface includes support, YouTube channel, and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: USGI Medical Domain Security
  slug: usgimedical-domain-security
  summary_line: TLSv1.3 · HSTS
slug: usgimedical
tags:
- Company
- Medical Devices
- Healthcare
- Endoscopy
- Gastroenterology
- Surgery
website: https://www.usgimedical.com/
---

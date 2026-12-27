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
- group: auth
  href: https://artifacts.apis.io/firsthand/security/firsthand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firsthand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.firsthandcares.com/
- group: company
  title: ''
  type: Blog
  url: https://www.firsthandcares.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firsthandcares.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/firsthand/privacy/firsthand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firsthand-privacy-policy.yml
created: '2026-07-17'
description: firsthand is a healthcare company delivering peer-based support to individuals living with serious mental illness and substance use disorders, helping them access care, benefits, and community resources. Its guides and specialists have lived experience of mental illness, and its HITRUST r2-certified helpinghand platform coordinates care across states including Florida, Ohio, Michigan, Virginia, and Washington. firsthand is a portfolio company of GV (Google Ventures). This profile is maintained by the API Evangelist network; firsthand publishes no public developer API, SDK, or documentation surface at this time.
image: https://static1.squarespace.com/static/6144f1478be5ff5cf2d7c926/t/69238d71009eea2aa021fe62/1765220077994/firsthand+social+preview.png?format=1500w
layout: provider
modified: '2026-07-19'
name: firsthand
nav: Providers
network: true
overview: 'firsthand is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Mental Health, and Behavioral Health.


  firsthand''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.02
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firsthand/firsthand-2026-07-25T214618.png
security:
- kind: domain-security
  name: firsthand Domain Security
  slug: firsthand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: firsthand
tags:
- Company
- Life Sciences
- Healthcare
- Mental Health
- Behavioral Health
- Peer Support
- Care Coordination
website: https://www.firsthandcares.com/
---

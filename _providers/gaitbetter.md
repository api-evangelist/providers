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
  href: https://artifacts.apis.io/gaitbetter/hosts/gaitbetter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gaitbetter-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gaitbetter.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gaitbetter.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.gaitbetter.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://www.gaitbetter.com/blog/
- group: auth
  href: https://artifacts.apis.io/gaitbetter/security/gaitbetter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gaitbetter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gaitbetter.com
coverage:
  checked: '2026-12-02'
  detail: No public API documentation or machine-readable contract was found after probing standard OpenAPI endpoints on api.gaitbetter.com.
  evidence:
  - status: no-response
    url: https://api.gaitbetter.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Gaitbetter provides VR-based gait training and fall prevention solutions for healthcare providers and patients. Leveraging AI and immersive technology, GaitBetter aims to improve mobility, reduce fall risk, and support rehabilitation professionals with advanced analytics and remote monitoring capabilities across the US, LATAM, and EMEA markets.
layout: provider
modified: '2026-12-02'
name: Gaitbetter
nav: Providers
network: true
overview: 'Gaitbetter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Virtual Reality, Rehabilitation, and Artificial Intelligence.


  Gaitbetter''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gaitbetter/gaitbetter-2026-12-08T211258.png
security:
- kind: domain-security
  name: Gaitbetter Domain Security
  slug: gaitbetter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gaitbetter
tags:
- Company
- Healthcare
- Virtual Reality
- Rehabilitation
- Artificial Intelligence
website: https://www.gaitbetter.com
---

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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.celum.com/en/privacy-policy/
- group: other
  href: https://artifacts.apis.io/celum/hosts/celum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/celum-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.celum.com/
- group: auth
  title: ''
  type: Security
  url: https://www.celum.com/en/security/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.celum.com/
- group: company
  title: ''
  type: Blog
  url: https://www.celum.com/en/blog/
- group: auth
  href: https://artifacts.apis.io/celum/security/celum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://celum.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.celum.com/en/pricing/
coverage:
  checked: '2026-11-16'
  detail: Developer portal requires sign‑in to access API specifications; openapi.json returned 404.
  evidence:
  - status: 404
    url: https://developers.celum.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-16'
description: CELUM provides a high‑end Digital Asset Management platform for brands and product‑centric organisations, enabling content creation, review, approval, and AI‑driven insights across retail, manufacturing, and consumer‑goods sectors. With over 25 years of experience, CELUM helps companies organise, enrich, and deliver digital assets at scale, supporting brand guidelines, digital rights management, and multi‑channel publishing.
image: https://www.celum.com/en/wp-content/uploads/sites/2/2021/03/CELUM.jpg
layout: provider
modified: '2026-11-16'
name: CELUM
nav: Providers
network: true
overview: 'CELUM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Asset Management, Content Management, Artificial Intelligence, and Enterprise.


  CELUM''s developer surface includes engineering blog, pricing, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 13.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CELUM Domain Security
  slug: celum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: celum
tags:
- Company
- Digital Asset Management
- Content Management
- Artificial Intelligence
- Enterprise
website: https://celum.com/
---

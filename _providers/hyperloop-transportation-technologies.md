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
  href: https://artifacts.apis.io/hyperloop-transportation-technologies/hosts/hyperloop-transportation-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperloop-transportation-technologies-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hyperlooptt.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hyperlooptt.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/hyperloop-transportation-technologies/security/hyperloop-transportation-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperloop-transportation-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyperlooptt.com/
coverage:
  checked: '2026-12-03'
  detail: HyperloopTT provides no public developer program or API documentation.
  evidence:
  - status: 0
    url: https://api.hyperlooptt.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hyperloop Transportation Technologies (HyperloopTT) was founded in 2013 and operates a global network of over 800 skilled professionals across five continents. The company partners with universities, corporations, and governments to develop high‑speed, low‑pressure tube transportation systems. Its mission is to accelerate the transition to sustainable, ultra‑fast travel, delivering innovative engineering, digital signalling, and safety solutions for hyperloop projects worldwide.
layout: provider
modified: '2026-12-03'
name: HyperloopTT
nav: Providers
network: true
overview: HyperloopTT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Engineering, Innovation, Sustainability, and Hyperloop.
random_paper: 32
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.04
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperloop-transportation-technologies/hyperloop-transportation-technologies-2026-12-08T215631.png
security:
- kind: domain-security
  name: HyperloopTT Domain Security
  slug: hyperloop-transportation-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hyperloop-transportation-technologies
tags:
- Transportation
- Engineering
- Innovation
- Sustainability
- Hyperloop
website: https://www.hyperlooptt.com/
---

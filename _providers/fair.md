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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/fair/hosts/fair-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fair-hosts.yml
- group: other
  href: https://artifacts.apis.io/fair/vendors/fair-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fair-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://fair.org/signup/
- group: build
  title: ''
  type: SDKs
  url: https://fair.org/topic/libraries/
- group: company
  title: ''
  type: Newsroom
  url: https://fair.org/topic/media/
- group: company
  title: ''
  type: Blog
  url: https://fair.org/topic/blog/
- group: auth
  href: https://artifacts.apis.io/fair/security/fair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fair.org/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider’s API host (https://api.fair.org/).
  evidence:
  - status: 0
    url: https://api.fair.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FAIR is a national progressive media watchdog group that challenges corporate media bias, spin, and misinformation. It produces investigative journalism, hosts the CounterSpin radio program, and offers resources to help the public detect bias in news media. FAIR operates a website with news, analysis, and educational materials, and it engages in advocacy and public education on media issues.
image: https://eadn-wc04-3257648.nxedge.io/wp-content/uploads/2026/06/FAIR-Web-Thumbnail-1.png
layout: provider
modified: '2026-12-01'
name: FAIR
nav: Providers
network: true
overview: 'FAIR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Advocacy, Journalism, Non-Profit, and Education.


  FAIR''s developer surface includes signup flow, engineering blog, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 8.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FAIR Domain Security
  slug: fair-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fair
tags:
- Media
- Advocacy
- Journalism
- Non-Profit
- Education
- Company
website: https://fair.org/
---

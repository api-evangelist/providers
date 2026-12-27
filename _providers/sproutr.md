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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sproutr/llms/sproutr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sproutr-llms.txt
- group: agent
  href: https://artifacts.apis.io/sproutr/well-known/sproutr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sproutr-well-known.yml
- group: other
  href: https://artifacts.apis.io/sproutr/hosts/sproutr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sproutr-hosts.yml
- group: other
  href: https://artifacts.apis.io/sproutr/vendors/sproutr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sproutr-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sproutr.com/blog
- group: auth
  href: https://artifacts.apis.io/sproutr/security/sproutr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sproutr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sproutr.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.sproutr.com/mcp
  - status: 200
    url: https://www.sproutr.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Sproutr is an insurance program design, compliance, and placement advisory firm. It helps MGAs, MGUs, startups, and carriers develop, file, and place insurance programs, offering services from concept through rate development, compliance filing, and carrier placement. The company provides expertise in program architecture, underwriting guidelines, pricing philosophy, and multistate filing, aiming to streamline insurance product launches and management.
image: https://static.wixstatic.com/media/73d8a3_8017b02aab41450fb879862eeaf474a4~mv2.jpg/v1/fill/w_2500,h_1666,al_c/73d8a3_8017b02aab41450fb879862eeaf474a4~mv2.jpg
layout: provider
modified: '2026-12-22'
name: Sproutr
nav: Providers
network: true
overview: 'Sproutr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Advisory, MGA, Program Design, and Compliance.


  Sproutr''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 16.6
      score: 8.0
      weight: 0.15
    base: 7.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sproutr Domain Security
  slug: sproutr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sproutr
tags:
- Insurance
- Advisory
- MGA
- Program Design
- Compliance
website: https://www.sproutr.com/
---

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
  href: https://artifacts.apis.io/raxio-group/hosts/raxio-group-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/raxio-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/raxio-group/vendors/raxio-group-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/raxio-group-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.raxiogroup.com/sign-up-early-and-get-a-lifetime-discount/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raxiogroup.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/raxio-group/security/raxio-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raxio-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raxiogroup.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.raxiogroup.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Raxio Group is a Tier III data centre provider operating across multiple African countries, offering carrier‑grade colocation, connectivity, and cloud‑ready infrastructure solutions. The company focuses on high‑availability facilities, robust power and cooling systems, and supports enterprises, telecoms, and cloud service providers seeking reliable, low‑latency access in the region. Raxio Group emphasizes security, sustainability, and scalable services to meet growing digital demand across Africa.
image: https://www.raxiogroup.com/wp-content/uploads/2026/10/raxio-white-blue.png
layout: provider
modified: '2026-12-20'
name: Raxio Group
nav: Providers
network: true
overview: 'Raxio Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Centre, Africa, Infrastructure, and Cloud.


  Raxio Group''s developer surface includes signup flow and 5 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raxio Group Domain Security
  slug: raxio-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: raxio-group
tags:
- Company
- Data Centre
- Africa
- Infrastructure
- Cloud
website: https://www.raxiogroup.com
---

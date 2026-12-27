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
  href: https://artifacts.apis.io/trio-pharmaceuticals/llms/trio-pharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trio-pharmaceuticals-llms.txt
- group: agent
  href: https://artifacts.apis.io/trio-pharmaceuticals/well-known/trio-pharmaceuticals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trio-pharmaceuticals-well-known.yml
- group: other
  href: https://artifacts.apis.io/trio-pharmaceuticals/hosts/trio-pharmaceuticals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trio-pharmaceuticals-hosts.yml
- group: other
  href: https://artifacts.apis.io/trio-pharmaceuticals/vendors/trio-pharmaceuticals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trio-pharmaceuticals-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.triopharmaceuticals.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.triopharmaceuticals.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.triopharmaceuticals.com/blog
- group: auth
  href: https://artifacts.apis.io/trio-pharmaceuticals/security/trio-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trio-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.triopharmaceuticals.com
coverage:
  checked: '2026-12-24'
  detail: Documentation is provided as markdown via Wix with no publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.triopharmaceuticals.com/get-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TRIO Pharmaceuticals, Inc. is a cancer therapeutics company developing novel dual‑action antibody drugs, including the TRIObody™ platform and antibody‑drug conjugates. The firm focuses on innovative treatments for oncology, collaborating with partners such as Ajinomoto Bio‑Pharma Services. Based in San Carlos, California, TRIO aims to advance its pipeline of next‑generation biologics to address unmet medical needs.
image: https://static.wixstatic.com/media/6cf7e0_7f79c1d625a84ee3833c2b0b56dc9219%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/6cf7e0_7f79c1d625a84ee3833c2b0b56dc9219%7Emv2.jpg
layout: provider
modified: '2026-12-23'
name: TRIO Pharmaceuticals
nav: Providers
network: true
overview: 'TRIO Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Oncology, Therapeutics, and Biopharma.


  TRIO Pharmaceuticals'' developer surface includes getting-started guide, engineering blog, and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.41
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
    developer_ergonomics: 14.0
    discoverability: 66.1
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
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TRIO Pharmaceuticals Domain Security
  slug: trio-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: trio-pharmaceuticals
tags:
- Company
- Biotechnology
- Oncology
- Therapeutics
- Biopharma
website: https://www.triopharmaceuticals.com
---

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
  href: https://artifacts.apis.io/petrichor/hosts/petrichor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/petrichor-hosts.yml
- group: other
  href: https://artifacts.apis.io/petrichor/vendors/petrichor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/petrichor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/petrichor/security/petrichor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petrichor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://petrichorbio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://petrichorbio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://petrichorbio.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Qokedas
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://petrichorbio.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://petrichorbio.com/talos
coverage:
  checked: '2026-12-23'
  detail: Petrichor Bio (Qokedas, Inc.) serves a four-page site (home, Talos SMS sign-up, privacy, terms) with no docs host, API reference or contract; api.petrichorbio.com and the root yielded no OpenAPI, GraphQL, MCP or agent card, and its GitHub org Qokedas holds only two research benchmark repos.
  evidence:
  - status: 200
    url: https://petrichorbio.com/
  - status: 404
    url: https://petrichorbio.com/docs
  - status: 200
    url: https://petrichorbio.com/talos
  - status: 200
    url: https://github.com/Qokedas
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Petrichor Bio, a brand of Qokedas, Inc. (Y Combinator Fall 2026), works with wet labs to record biology experiments in full -- every instrument file, the scientist's reasoning at each step and the surrounding context -- to build training data that helps AI models become better scientists, starting in cell biology. It also operates Talos, an AI assistant users reach by SMS, and publishes open scientific-agent benchmarks (AUbench-lite, Blackbox-Science) on GitHub. It publishes no public developer API.
image: https://petrichorbio.com/img/plate1.jpg
layout: provider
modified: '2026-12-23'
name: Petrichor Bio
nav: Providers
network: true
overview: Petrichor Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Artificial Intelligence, Training Data, and Life Sciences.
random_paper: 16
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Petrichor Bio Domain Security
  slug: petrichor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: petrichor
tags:
- Company
- Biotechnology
- Artificial Intelligence
- Training Data
- Life Sciences
- Lab Data
- Y Combinator
website: https://petrichorbio.com/
---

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
- group: agent
  href: https://artifacts.apis.io/ocpmgmt/llms/ocpmgmt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocpmgmt-llms.txt
- group: other
  href: https://artifacts.apis.io/ocpmgmt/hosts/ocpmgmt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ocpmgmt-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ocpmgmt.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://ocpmgmt.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://ocpmgmt.com/team/
- group: auth
  href: https://artifacts.apis.io/ocpmgmt/security/ocpmgmt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocpmgmt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ocpmgmt.com
coverage:
  checked: '2026-12-14'
  detail: The provider's website offers only HTML pages with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://ocpmgmt.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Orthopedic Care Partners (OCP) is a strategic growth platform for high‑performing orthopedic practices. It provides integrated services including practice management solutions, data analytics, physician recruitment, and value‑based care initiatives. OCP leverages a national footprint of clinics, ambulatory surgery centers, and physician partners to deliver superior patient experiences and scalable infrastructure for orthopedic providers.
layout: provider
modified: '2026-12-14'
name: Orthopedic Care Partners
nav: Providers
network: true
overview: Orthopedic Care Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Orthopedics, Healthcare, Practice Management, Data Analytics, and Physician Recruitment.
random_paper: 39
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orthopedic Care Partners Domain Security
  slug: ocpmgmt-domain-security
  summary_line: DMARC
slug: ocpmgmt
tags:
- Orthopedics
- Healthcare
- Practice Management
- Data Analytics
- Physician Recruitment
website: https://ocpmgmt.com
---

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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/seturos-com/well-known/seturos-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seturos-com-security.txt
- group: agent
  href: https://artifacts.apis.io/seturos-com/well-known/seturos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seturos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/seturos-com/hosts/seturos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seturos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seturos-com/vendors/seturos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seturos-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seturos-com/security/seturos-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seturos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seturos-com/security/seturos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seturos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seturos.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seturos.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seturos.com/terms
- group: auth
  title: ''
  type: Security
  url: https://seturos.com/security
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's API hosts.
  evidence:
  - status: 0
    url: https://api.seturos.com/openapi.json
  - status: 0
    url: https://api.seturos.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Seturos provides AI memory across ChatGPT, Claude and other AI tools, enabling users to carry context between conversations. The platform offers extensions for browsers, a web app, and integrations with multiple AI services, focusing on privacy and security. Users can start for free, with paid plans for teams, and the service emphasizes data deletion on request and does not train models on stored data.
image: https://seturos.com/opengraph-image.png?7357cac1b2d59297
layout: provider
modified: '2026-11-24'
name: Seturos
nav: Providers
network: true
overview: Seturos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Integration, Privacy, and Collaboration.
random_paper: 33
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.31
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seturos Domain Security
  slug: seturos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Seturos Vulnerability Disclosure
  slug: seturos-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: seturos-com
tags:
- Artificial Intelligence
- Memory
- Integration
- Privacy
- Collaboration
website: https://seturos.com/
---

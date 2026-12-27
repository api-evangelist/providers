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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/echo-neurotechnologies/llms/echo-neurotechnologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echo-neurotechnologies-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/echo-neurotechnologies/well-known/echo-neurotechnologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echo-neurotechnologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/echo-neurotechnologies/hosts/echo-neurotechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/echo-neurotechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/echo-neurotechnologies/vendors/echo-neurotechnologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/echo-neurotechnologies-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.echo.bio/terms-conditions-123
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.echo.bio/privacy-123
- group: auth
  href: https://artifacts.apis.io/echo-neurotechnologies/security/echo-neurotechnologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echo-neurotechnologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echo-neurotechnologies/security/echo-neurotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echo-neurotechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.echo.bio/
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec found at the API host https://api.echo.bio/.
  evidence:
  - status: 0
    url: https://api.echo.bio/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: 'Echo Neurotechnologies is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-30'
name: Echo Neurotechnologies
nav: Providers
network: true
overview: Echo Neurotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 17
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Echo Neurotechnologies Domain Security
  slug: echo-neurotechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Echo Neurotechnologies Vulnerability Disclosure
  slug: echo-neurotechnologies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: echo-neurotechnologies
tags:
- Company
website: https://www.echo.bio/
---

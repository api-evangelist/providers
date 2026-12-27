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
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 24.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/easybits-cloud/llms/easybits-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easybits-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/easybits-cloud/well-known/easybits-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easybits-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/easybits-cloud/hosts/easybits-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easybits-cloud-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://easybits.cloud/status
- group: start
  title: ''
  type: Login
  url: https://easybits.cloud/login
- group: docs
  title: ''
  type: Documentation
  url: https://easybits.cloud/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://easybits.cloud/developers
- group: company
  title: ''
  type: Blog
  url: https://easybits.cloud/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.easybits.cloud/llms/quickstart.txt
- group: docs
  title: ''
  type: APIReference
  url: https://easybits.cloud/llms.txt
- group: auth
  href: https://artifacts.apis.io/easybits-cloud/security/easybits-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easybits-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easybits.cloud/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://easybits.cloud/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://easybits.cloud/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.easybits.cloud/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.easybits.cloud/.well-known/skills/index.json
created: '2026-11-06'
description: 'easybits-cloud is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.easybits.cloud/og-expertos-ia.png
layout: provider
modified: '2026-11-06'
name: easybits-cloud
nav: Providers
network: true
overview: 'easybits-cloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  easybits-cloud''s developer surface includes documentation, engineering blog, getting-started guide, API reference, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 17.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: easybits-cloud Domain Security
  slug: easybits-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: easybits-cloud
tags:
- Company
website: https://easybits.cloud/
---

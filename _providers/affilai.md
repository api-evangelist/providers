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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/affilai/llms/affilai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affilai-llms.txt
- group: agent
  href: https://artifacts.apis.io/affilai/well-known/affilai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/affilai-well-known.yml
- group: other
  href: https://artifacts.apis.io/affilai/hosts/affilai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/affilai-hosts.yml
- group: other
  href: https://artifacts.apis.io/affilai/vendors/affilai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/affilai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://auth.affil.ai/en/login
- group: company
  title: ''
  type: Blog
  url: https://www.affil.ai/blog
- group: auth
  href: https://artifacts.apis.io/affilai/security/affilai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affilai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://affil.ai/
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: timeout
    url: https://api.affil.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Affil.ai provides AI-powered compliance and monitoring solutions for affiliate marketing, helping businesses keep tabs on all their affiliates and automatically detect compliance issues. The platform leverages artificial intelligence to analyze affiliate activity, flag policy violations, and ensure regulatory adherence, reducing risk and operational overhead for marketers.
image: https://cdn.prod.website-files.com/67ac70707f451efb711cb500/67c04b49f2a54f1b8a92047c_Frame%20381.png
layout: provider
modified: '2026-12-06'
name: Affil.ai
nav: Providers
network: true
overview: 'Affil.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliate Marketing, Compliance Monitoring, Artificial Intelligence, and Content Monitoring.


  Affil.ai''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/affilai/affilai-2026-12-08T091428.png
security:
- kind: domain-security
  name: Affil.ai Domain Security
  slug: affilai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: affilai
tags:
- Affiliate Marketing
- Compliance Monitoring
- Artificial Intelligence
- Content Monitoring
website: https://affil.ai/
---

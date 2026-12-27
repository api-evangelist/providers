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
  href: https://artifacts.apis.io/finsynth/llms/finsynth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finsynth-llms.txt
- group: other
  href: https://artifacts.apis.io/finsynth/hosts/finsynth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finsynth-hosts.yml
- group: other
  href: https://artifacts.apis.io/finsynth/vendors/finsynth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finsynth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nj5uoj11j293i3fb-help.finsynth.ai/legal/terms-of-service.pdf
- group: operate
  title: ''
  type: Support
  url: https://finsynth.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nj5uoj11j293i3fb-help.finsynth.ai/legal/privacy-policy.pdf
- group: auth
  href: https://artifacts.apis.io/finsynth/security/finsynth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finsynth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finsynth.ai/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract discovered after probing all known hosts.
  evidence:
  - status: 200
    url: https://finsynth.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: FinSynth builds auditable AI research infrastructure for investment research teams, enabling AI agents to execute complex workflows while tracing every output back to its source. Backed by Accel and industry veterans, the platform covers filings, transcripts, reports, and presentations, offering verifiable, decision‑ready research. Users can sign up for free, upgrade to pro, or obtain enterprise capabilities, ensuring transparency and consistency across investment analysis.
image: https://finsynth.ai/assets/img/og-card.png
layout: provider
modified: '2026-12-16'
name: FinSynth
nav: Providers
network: true
overview: 'FinSynth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Research, and Auditable.


  FinSynth''s developer surface includes support and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.04
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FinSynth Domain Security
  slug: finsynth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finsynth
tags:
- Company
- Artificial Intelligence
- Finance
- Research
- Auditable
- Investment
website: https://finsynth.ai/
---

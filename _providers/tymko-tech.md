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
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/tymko-tech/conformance/tymko-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tymko-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tymko-tech/llms/tymko-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tymko-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/tymko-tech/well-known/tymko-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tymko-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/tymko-tech/hosts/tymko-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tymko-tech-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tymko.tech/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.tymko.tech/blog/
- group: auth
  href: https://artifacts.apis.io/tymko-tech/security/tymko-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tymko-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tymko.tech/
coverage:
  checked: '2026-11-27'
  detail: Provider's documentation pages are HTML only with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.tymko.tech/get-a-quote/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: 'tymko-tech is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.tymko.tech/og-image.jpg
layout: provider
modified: '2026-11-27'
name: Tymko Tech
nav: Providers
network: true
overview: 'Tymko Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include IT Consulting, Cybersecurity, Automation, Infrastructure, and Audit.


  Tymko Tech''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tymko Tech Domain Security
  slug: tymko-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tymko-tech
tags:
- IT Consulting
- Cybersecurity
- Automation
- Infrastructure
- Audit
website: https://tymko.tech/
---

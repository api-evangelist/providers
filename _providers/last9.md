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
    agent_skills: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/last9/llms/last9-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/last9-llms.txt
- group: agent
  href: https://artifacts.apis.io/last9/well-known/last9-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/last9-well-known.yml
- group: other
  href: https://artifacts.apis.io/last9/hosts/last9-hosts.yml
  title: ''
  type: Hosts
  url: hosts/last9-hosts.yml
- group: other
  href: https://artifacts.apis.io/last9/vendors/last9-vendors.yml
  title: ''
  type: Vendors
  url: vendors/last9-vendors.yml
- group: build
  href: https://artifacts.apis.io/last9/packages/last9-packages.yml
  title: ''
  type: Packages
  url: packages/last9-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://last9.io/terms/
- group: build
  title: ''
  type: SDKs
  url: https://last9.io/blog/tag/sdk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://last9.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://last9.io/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://last9.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://last9.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://last9.io/docs/introduction/
- group: auth
  href: https://artifacts.apis.io/last9/security/last9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/last9-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://last9.io/
- group: docs
  title: ''
  type: Documentation
  url: https://last9.io/docs/
- group: commercial
  href: https://artifacts.apis.io/last9/terms/last9-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/last9-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/last9/privacy/last9-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/last9-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/last9/eligibility/last9-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/last9-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/last9/data-license/last9-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/last9-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://last9.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.last9.io/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-28'
  detail: OpenAPI endpoint https://app.last9.io/openapi.json returned HTML instead of a spec.
  evidence:
  - status: 200
    url: https://app.last9.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Last9 provides a unified observability platform for developers, SREs, and AI agents, offering metrics, logs, traces, and APM in a single view with full visibility and cost control. The service aims to simplify monitoring and debugging across modern cloud environments, integrating with popular tooling and supporting automated insights.
image: https://last9.io/thumbnails/home.jpg
layout: provider
modified: '2026-10-28'
name: Last9
nav: Providers
network: true
overview: 'Last9 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Monitoring, DevOps, and Artificial Intelligence.


  Last9''s developer surface includes pricing, changelog, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 23.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.66
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/last9/last9-2026-11-03T134846.png
security:
- kind: domain-security
  name: Last9 Domain Security
  slug: last9-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: last9
tags:
- Company
- Observability
- Monitoring
- DevOps
- Artificial Intelligence
website: https://last9.io/
---

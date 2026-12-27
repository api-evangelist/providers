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
  href: https://artifacts.apis.io/dispatchlabs/llms/dispatchlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dispatchlabs-llms.txt
- group: other
  href: https://artifacts.apis.io/dispatchlabs/hosts/dispatchlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dispatchlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/dispatchlabs/vendors/dispatchlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dispatchlabs-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dispatchlabs.co/blog/category/guides/
- group: auth
  href: https://artifacts.apis.io/dispatchlabs/security/dispatchlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dispatchlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dispatchlabs.co
- group: company
  title: ''
  type: Blog
  url: https://www.dispatchlabs.co/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dispatchlabs.co/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dispatchlabs.co/terms/
- group: company
  title: ''
  type: About
  url: https://www.dispatchlabs.co/about.html
- group: other
  title: ''
  type: Services
  url: https://www.dispatchlabs.co/services/ai-agents/
coverage:
  checked: '2026-11-30'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://dispatchlabs.co/blog/category/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Dispatch Labs is a founder‑led AI agents and automation studio based in Kelowna, British Columbia. The company builds custom AI‑driven workflows and automation solutions for clients across Canada, focusing on eliminating operational bottlenecks. Their services include AI agent development, daily brief automation, and consulting to streamline business processes. Dispatch Labs emphasizes a hands‑on approach without account managers, delivering end‑to‑end solutions from design through deployment.
layout: provider
modified: '2026-11-30'
name: Dispatch Labs
nav: Providers
network: true
overview: 'Dispatch Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Consulting, Kelowna, and Canada.


  Dispatch Labs'' developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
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
security:
- kind: domain-security
  name: Dispatch Labs Domain Security
  slug: dispatchlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dispatchlabs
tags:
- Artificial Intelligence
- Automation
- Consulting
- Kelowna
- Canada
website: https://www.dispatchlabs.co
---

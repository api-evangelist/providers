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
- group: agent
  href: https://artifacts.apis.io/sellantica-ai/llms/sellantica-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sellantica-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sellantica-ai/well-known/sellantica-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sellantica-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sellantica-ai/hosts/sellantica-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sellantica-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sellantica-ai/vendors/sellantica-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sellantica-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sellantica.ai/datenschutz.html
- group: company
  title: ''
  type: Newsroom
  url: https://sellantica.ai/news/
- group: company
  title: ''
  type: Blog
  url: https://sellantica.ai/blog/
- group: auth
  href: https://artifacts.apis.io/sellantica-ai/security/sellantica-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sellantica-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sellantica.ai/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at the API host.
  evidence:
  - status: error
    url: https://api.sellantica.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sellantica provides an AI‑powered Amazon PPC (pay‑per‑click) advertising platform that helps sellers, vendors, KDP authors and agencies optimise their Amazon ad campaigns. The tool offers automated campaign creation, keyword harvesting, budget management, performance analytics and integration with Amazon Marketplace accounts. Developed by experienced Amazon sellers, it combines machine‑learning insights with a user‑friendly interface to reduce ad spend and increase sales.
image: https://sellantica.ai/og-image.png
layout: provider
modified: '2026-11-24'
name: Sellantica
nav: Providers
network: true
overview: 'Sellantica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Amazon, PPC, Advertising, and Artificial Intelligence.


  Sellantica''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sellantica Domain Security
  slug: sellantica-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sellantica-ai
tags:
- Company
- Amazon
- PPC
- Advertising
- Artificial Intelligence
- E-Commerce
website: https://sellantica.ai/
---

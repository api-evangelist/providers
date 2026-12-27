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
- group: other
  href: https://artifacts.apis.io/noeri/hosts/noeri-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noeri-hosts.yml
- group: other
  href: https://artifacts.apis.io/noeri/vendors/noeri-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/noeri-vendors.yml
- group: auth
  href: https://artifacts.apis.io/noeri/security/noeri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noeri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noeri.ai
- group: company
  title: ''
  type: Blog
  url: https://noeri.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noeri.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noeri.ai/privacy/
coverage:
  checked: '2026-12-24'
  detail: Noeri is a research-stage AI company (announced its $110M raise on 2026-11-16) whose site offers no developer portal, no docs host, no API reference, and no GitHub org; the only engagement path on noeri.ai is the sales email create@noeri.ai, and contract discovery against noeri.ai and api.noeri.ai found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://noeri.ai
  - status: 200
    url: https://noeri.ai/blog/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Noeri is an AI company building self-improving, specialized artificial intelligence systems that learn from real production work. Co-founded by Yejin Choi (MacArthur Fellow, Stanford Professor of Computer Science) and Carlos Guestrin (XGBoost co-creator and director of the Stanford AI Lab), the team helps enterprises build custom agents from their own data and expertise. The agents keep learning on the job, refine their own skills and tools as they work, and train their own models so each part of a task runs on the model that performs it best. Quality and cost are measured on the customer's own traffic and metrics rather than public benchmarks. Noeri is headquartered in Palo Alto and Zurich.
image: https://noeri.ai/og/noeri-hero-1200x630.jpg
layout: provider
modified: '2026-12-24'
name: Noeri
nav: Providers
network: true
overview: 'Noeri is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Machine Learning, and Continual Learning.


  Noeri''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Noeri Domain Security
  slug: noeri-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: noeri
tags:
- Company
- Artificial Intelligence
- AI Agents
- Machine Learning
- Continual Learning
- Specialized AI
- Enterprise AI
- Research
website: https://noeri.ai
---

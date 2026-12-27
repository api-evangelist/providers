---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tendem-ai/plans/tendem-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tendem-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tendem-ai/llms/tendem-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tendem-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/tendem-ai/hosts/tendem-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tendem-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tendem-ai/security/tendem-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tendem-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tendem.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://tendem.ai/for/dev
- group: commercial
  title: ''
  type: Pricing
  url: https://tendem.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tendem.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tendem.ai/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://tendem.ai/blog
coverage:
  checked: '2026-11-27'
  detail: The provider’s documentation pages are HTML only and no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://tendem.ai
  - status: 404
    url: https://api.tendem.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tendem provides AI‑assisted task completion by combining large language models with vetted human experts. Users submit tasks ranging from copywriting and design to data scraping and research, and receive results after multi‑layer quality assurance. The platform offers a pay‑per‑task pricing model, no subscription, and integrates with the MCP ecosystem for developers to automate workflows.
image: https://framerusercontent.com/assets/VFmxcEXdtRGCvy0CxjKZshlGy9A.png
layout: provider
modified: '2026-11-26'
name: Tendem
nav: Providers
network: true
overview: 'Tendem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Task Completion, and Marketplace.


  Tendem''s developer surface includes documentation, pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Tendem Plans Pricing
  plan_count: 3
  slug: tendem-ai-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tendem Domain Security
  slug: tendem-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tendem-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Task Completion
- Marketplace
website: https://tendem.ai/
---

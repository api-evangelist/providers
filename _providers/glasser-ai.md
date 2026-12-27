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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Glasser Agentic Access
  operation_count: 1
  slug: glasser-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.glasser.ai
  baseurl_source: declared
  description: The Solutions API from Glasser — 1 operation(s) for solutions.
  name: Glasser Solutions API
  slug: glasser-ai-solutions-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/glasser-ai/agentic-access/glasser-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glasser-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/glasser-ai/rules/glasser-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/glasser-ai-rules.yml
- group: build
  href: https://artifacts.apis.io/glasser-ai/cli/glasser-ai-cli.yml
  title: ''
  type: CLI
  url: cli/glasser-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/glasser-ai/conventions/glasser-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/glasser-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/glasser-ai/conventions/glasser-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glasser-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/glasser-ai/conformance/glasser-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glasser-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glasser-ai/llms/glasser-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glasser-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/glasser-ai/well-known/glasser-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glasser-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/glasser-ai/hosts/glasser-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glasser-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/glasser-ai/vendors/glasser-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glasser-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glasser.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glasser.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://glasser.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://glasser.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://glasser.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://glasser.ai/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://glasser.ai/docs/setup-skill
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.glasser.ai</a
- group: auth
  href: https://artifacts.apis.io/glasser-ai/security/glasser-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glasser-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glasser.ai/
created: '2026-11-10'
description: Glasser provides pay‑as‑you‑go APIs that give AI agents access to people, company, web search and SEO data through a single API key. The platform offers a range of data sources such as people lookup, company information, web search results, and SEO metrics, all billed per request with no subscription required. It emphasizes easy integration for AI agents and developers, with transparent pricing and a developer portal for quick onboarding.
image: https://glasser.ai/images/blog/why-we-built-glasser.webp
layout: provider
modified: '2026-11-10'
name: Glasser
nav: Providers
network: true
overview: 'Glasser publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Solutions API. Tagged areas include Artificial Intelligence, Data, Search, SEO, and Pay-as-you-go.


  The Glasser catalog on APIs.io includes 1 Spectral governance ruleset.


  Glasser''s developer surface includes CLI, pricing, documentation, engineering blog, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Glasser API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: glasser-ai-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 35.3
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/glasser-ai/glasser-ai-2026-12-08T212445.png
security:
- kind: domain-security
  name: Glasser Domain Security
  slug: glasser-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glasser-ai
tags:
- Artificial Intelligence
- Data
- Search
- SEO
- Pay-as-you-go
- Company
website: https://glasser.ai/
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: quarter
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/oioioi-ai/plans/oioioi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oioioi-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/oioioi-ai/cli/oioioi-ai-cli.yml
  title: ''
  type: CLI
  url: cli/oioioi-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/oioioi-ai/well-known/oioioi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oioioi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/oioioi-ai/hosts/oioioi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oioioi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/oioioi-ai/vendors/oioioi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oioioi-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oioioi.ai/resources
- group: auth
  href: https://artifacts.apis.io/oioioi-ai/security/oioioi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oioioi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oioioi.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oioioi.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oioioi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oioioi.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.oioioi.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.oioioi.ai/support
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.oioioi.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Oi Oi provides an AI‑powered marketplace and workflow platform that connects large language models such as ChatGPT, Claude, Codex, and Gemini with enterprise‑grade guardrails, context management, and skill orchestration. Teams can securely share and reuse prompts, data connections, and automation workflows across multiple AI providers, while the platform enforces compliance, privacy, and industry‑specific regulations. Oi Oi’s solutions span construction, fashion, fitness, property management, real‑estate, and automotive sectors, offering tailored feature sets for each industry.
image: https://www.oioioi.ai/brand/oi-logo-square.png
layout: provider
modified: '2026-11-19'
name: Oi Oi
nav: Providers
network: true
overview: 'Oi Oi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Enterprise, Workflows, and Industry Solutions.


  Oi Oi''s developer surface includes CLI, getting-started guide, pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: Oi Oi Plans Pricing
  plan_count: 4
  slug: oioioi-ai-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.47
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
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oi Oi Domain Security
  slug: oioioi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oioioi-ai
tags:
- Artificial Intelligence
- Marketplace
- Enterprise
- Workflows
- Industry Solutions
website: https://www.oioioi.ai/
---

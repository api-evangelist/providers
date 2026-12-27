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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tiriel-ai/plans/tiriel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiriel-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tiriel-ai/llms/tiriel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiriel-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/tiriel-ai/hosts/tiriel-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiriel-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/tiriel-ai/integrations/tiriel-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tiriel-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tiriel-ai/vendors/tiriel-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tiriel-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://tiriel.ai/product/security
- group: auth
  href: https://artifacts.apis.io/tiriel-ai/security/tiriel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiriel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiriel.ai
- group: company
  title: ''
  type: Blog
  url: https://tiriel.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://tiriel.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://tiriel.ai/guides/create-your-account
- group: commercial
  title: ''
  type: Pricing
  url: https://tiriel.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiriel.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiriel.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://tiriel.ai/faq
- group: start
  title: ''
  type: Login
  url: https://app.tiriel.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.tiriel.ai/onboarding
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tirielai/
- group: build
  title: ''
  type: Integrations
  url: https://tiriel.ai/product/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tiriel.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://tiriel.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://tiriel.ai/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://tiriel.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: Tiriel sells a managed AI dispatch workforce used through app.tiriel.ai; its site, llms.txt, guides and integrations page describe no public API, SDK, MCP server or developer program, and api.tiriel.ai answers only a 502 at its root.
  evidence:
  - status: 200
    url: https://tiriel.ai/llms.txt
  - status: 200
    url: https://tiriel.ai/product/integrations
  - status: 502
    url: https://api.tiriel.ai/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Tiriel (Tiriel, Inc., San Francisco; Y Combinator-backed) is an AI workforce for freight dispatch on the carrier side: four AI agents - Auditor, Planner, Scout and Closer - vet brokers and carriers against FMCSA authority, bonds and insurance, read truck capacity from ELDs, search load boards and broker inboxes, and negotiate rates by phone and email under rules the dispatcher sets. It serves independent dispatchers, owner operators, small carriers and fleet owners in the United States. Tiriel publishes no public API or developer program; it works inside customers'' own load board, Gmail/Outlook and ELD accounts.'
image: https://cdn.prod.website-files.com/6b19a51bb3fd76f041f10164/6b1c3e75aea6a17ac306ab9b_og-home-v4.jpg
layout: provider
modified: '2026-12-24'
name: Tiriel
nav: Providers
network: true
overview: 'Tiriel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Freight, and Logistics.


  Tiriel''s developer surface includes engineering blog, documentation, getting-started guide, pricing, support, signup flow, and 17 more developer resources.'
plans:
- name: Tiriel Plans Pricing
  plan_count: 4
  slug: tiriel-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Tiriel Rate Limits
  slug: tiriel-ai-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 24.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tiriel Domain Security
  slug: tiriel-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tiriel-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Freight
- Logistics
- Trucking
- Dispatch
- Transportation
website: https://tiriel.ai
---

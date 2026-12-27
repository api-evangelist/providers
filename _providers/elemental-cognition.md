---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- group: company
  title: ''
  type: Website
  url: https://ec.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ElementalCognition
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elementalcognition
- group: auth
  href: https://artifacts.apis.io/elemental-cognition/security/elemental-cognition-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elemental-cognition-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/elemental-cognition/plans/elemental-cognition-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elemental-cognition-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elemental-cognition/rate-limits/elemental-cognition-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elemental-cognition-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/elemental-cognition/llms/elemental-cognition-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elemental-cognition-llms.txt
coverage:
  checked: '2026-08-12'
  detail: 'Elemental Cognition''s own site ec.ai now terminates no TLS on 443 and returns Cloudflare "error code: 1001" (origin unresolvable) on 80 — the last successful Internet Archive capture is 2024-11-24 — while its product subdomains cogent.ec.ai and cora.ec.ai are dangling DNS records answering with certificates for unrelated third parties, so no public surface of any kind remains to profile.'
  evidence:
  - status: 409
    url: http://ec.ai/
  - status: 0
    url: https://ec.ai/
  - status: 401
    url: https://cora.ec.ai/.well-known/agent-card.json
  - status: 200
    url: https://github.com/ElementalCognition
  reason: defunct
  state: none
created: '2026-08-12'
description: 'Elemental Cognition is a New York based artificial intelligence company founded in 2015 by Dr. David Ferrucci, the researcher who led the IBM Watson Jeopardy! project. The company builds a neuro-symbolic AI platform that pairs fine-tuned large language models with a formal, multi-strategy reasoning engine, so that answers are produced by the reasoning engine over an explicit Formal Knowledge Model rather than by the language model itself. The platform is marketed for high-stakes decision work in supply chain, life sciences, higher education, travel and investment management, and it was the reasoning layer behind Bridgewater''s AI investment fund. Elemental Cognition packaged this as the Cogent and Cora enterprise applications, delivered as SaaS on Google Cloud, in a customer''s own cloud, or on premises. The company does not run a public developer program: the platform generates callable cloud APIs automatically from each customer''s own knowledge model, so the contract is
  tenant-specific and never published publicly.'
image: https://avatars.githubusercontent.com/u/62571121?v=4
layout: provider
modified: '2026-08-12'
name: Elemental Cognition
nav: Providers
network: true
overview: Elemental Cognition is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Natural Language Processing, and Reasoning.
plans:
- name: Elemental Cognition Plans Pricing
  plan_count: 0
  slug: elemental-cognition-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Elemental Cognition Rate Limits
  slug: elemental-cognition-rate-limits
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elemental Cognition Domain Security
  slug: elemental-cognition-domain-security
  summary_line: DMARC
slug: elemental-cognition
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Reasoning
- Enterprise AI
- Knowledge Models
- Decision Support
website: https://ec.ai/
---

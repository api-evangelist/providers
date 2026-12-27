---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 7.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: What’s That Model Agentic Access
  operation_count: 5
  slug: whatsthatmodel-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: API providing model listings, comparisons and finder endpoints.
  name: What’s That Model API
  slug: whats-that-model-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/whatsthatmodel-com/agentic-access/whatsthatmodel-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whatsthatmodel-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/whatsthatmodel-com/plans/whatsthatmodel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whatsthatmodel-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whatsthatmodel-com/rules/whatsthatmodel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/whatsthatmodel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/whatsthatmodel-com/errors/whatsthatmodel-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whatsthatmodel-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whatsthatmodel-com/conformance/whatsthatmodel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whatsthatmodel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whatsthatmodel-com/llms/whatsthatmodel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whatsthatmodel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/whatsthatmodel-com/mcp/whatsthatmodel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whatsthatmodel-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/whatsthatmodel-com/hosts/whatsthatmodel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatsthatmodel-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://whatsthatmodel.com/media/influencers/16-porcelain-gym-v2/original.png
- group: auth
  href: https://artifacts.apis.io/whatsthatmodel-com/security/whatsthatmodel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatsthatmodel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatsthatmodel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://whatsthatmodel.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://whatsthatmodel.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatsthatmodel.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whatsthatmodel.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://whatsthatmodel.com/contact/
- group: agent
  title: ''
  type: llms.txt
  url: https://whatsthatmodel.com/llms.txt
created: '2026-11-28'
description: What’s That Model is an independent AI model decision guide that helps users choose generative‑media models for specific creative tasks. The site curates model capabilities, provides editorial comparisons, and offers practical access paths, while transparently disclosing affiliate relationships and licensing. Operated by Riccardo, it aims to simplify model selection for video, image, ad, and influencer content creation.
image: https://whatsthatmodel.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at whatsthatmodel.com.
  name: What’s That Model MCP Server
  slug: whatsthatmodel-com-mcp-yml
modified: '2026-11-28'
name: What’s That Model
nav: Providers
network: true
overview: 'What’s That Model is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative Media, Model Comparison, and Affiliate Disclosure.


  The What’s That Model catalog on APIs.io includes 1 Spectral governance ruleset.


  What’s That Model''s developer surface includes documentation, pricing, and 15 more developer resources.'
plans:
- name: What’s That Model Plans Pricing
  plan_count: 1
  slug: whatsthatmodel-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: What’s That Model API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: whatsthatmodel-com-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 17.9
      score: 14.3
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.69
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: What’s That Model Domain Security
  slug: whatsthatmodel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: whatsthatmodel-com
tags:
- Company
- Artificial Intelligence
- Generative Media
- Model Comparison
- Affiliate Disclosure
website: https://whatsthatmodel.com/
---

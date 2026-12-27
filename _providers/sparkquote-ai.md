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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for SparkQuote NEC calculators and AI estimator. Documentation is at the Guides page.
  name: SparkQuote API
  slug: sparkquote-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sparkquote-ai/plans/sparkquote-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparkquote-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sparkquote-ai/llms/sparkquote-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparkquote-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sparkquote-ai/mcp/sparkquote-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sparkquote-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/sparkquote-ai/hosts/sparkquote-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparkquote-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkquote-ai/vendors/sparkquote-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sparkquote-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkquote.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.sparkquote.ai/sign-up
- group: auth
  title: ''
  type: Security
  url: https://sparkquote.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkquote.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sparkquote.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://sparkquote.ai/guides
- group: auth
  href: https://artifacts.apis.io/sparkquote-ai/security/sparkquote-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sparkquote-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sparkquote-ai/security/sparkquote-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkquote-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkquote.ai/
created: '2026-11-25'
description: SparkQuote provides free NEC calculators and an AI-powered estimator tailored for electrical contractors. Users can upload project plans, review material counts, and generate proposals efficiently. The platform combines industry-standard code requirements with machine learning to streamline takeoffs, reduce errors, and accelerate bid preparation, helping contractors win more jobs and improve profitability.
image: https://sparkquote.ai/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at sparkquote.ai.
  name: SparkQuote MCP Server
  slug: sparkquote-ai-mcp-yml
modified: '2026-11-25'
name: SparkQuote
nav: Providers
network: true
overview: 'SparkQuote is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Estimating, Electrical, Contractors, and NEC.


  SparkQuote''s developer surface includes signup flow, pricing, documentation, and 11 more developer resources.'
plans:
- name: SparkQuote Plans Pricing
  plan_count: 3
  slug: sparkquote-ai-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 23.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SparkQuote Domain Security
  slug: sparkquote-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SparkQuote Trust Center
  slug: sparkquote-ai-trust-center
  summary_line: trust center published
slug: sparkquote-ai
tags:
- Artificial Intelligence
- Estimating
- Electrical
- Contractors
- NEC
website: https://sparkquote.ai/
---

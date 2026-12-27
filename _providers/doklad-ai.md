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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/doklad-ai/plans/doklad-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doklad-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/doklad-ai/llms/doklad-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doklad-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/doklad-ai/well-known/doklad-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doklad-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/doklad-ai/hosts/doklad-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doklad-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doklad.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://doklad.ai/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doklad.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://doklad.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://doklad.ai/blog
- group: auth
  href: https://artifacts.apis.io/doklad-ai/security/doklad-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doklad-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doklad.ai/
coverage:
  checked: '2026-11-05'
  detail: The provider's site lists an API reference at https://doklad.ai/api but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract is available.
  evidence:
  - status: 404
    url: https://doklad.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: 'doklad-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://doklad.ai/api/og-image?title=Kompletn%C3%AD+fakturace+zdarma&subtitle=Doklad.ai
layout: provider
modified: '2026-11-05'
name: Doklad.ai
nav: Providers
network: true
overview: 'Doklad.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Doklad.ai''s developer surface includes signup flow, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Doklad.ai Plans Pricing
  plan_count: 1
  slug: doklad-ai-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 8.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 37.5
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Doklad.ai Domain Security
  slug: doklad-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: doklad-ai
tags:
- Company
website: https://doklad.ai/
---

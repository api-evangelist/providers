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
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WeFetch AI provides AI‑agentic shopping barcode services via GTIN lookup and related endpoints. Documentation is available at the company website.
  name: WeFetch AI API
  slug: wefetch-ai-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/wefetch-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/wefetch-ai/security/wefetch-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wefetch-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wefetch-ai/llms/wefetch-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wefetch-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/wefetch-ai/a2a/wefetch-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wefetch-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/wefetch-ai/well-known/wefetch-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wefetch-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/wefetch-ai/well-known/wefetch-ai-rco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wefetch-ai-rco-security.txt
- group: auth
  href: https://artifacts.apis.io/wefetch-ai/well-known/wefetch-ai-allooloo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wefetch-ai-allooloo-security.txt
- group: agent
  href: https://artifacts.apis.io/wefetch-ai/well-known/wefetch-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wefetch-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wefetch-ai/hosts/wefetch-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wefetch-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wefetch-ai/vendors/wefetch-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wefetch-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wefetch.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wefetch.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/wefetch-ai/security/wefetch-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wefetch-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wefetch-ai/security/wefetch-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wefetch-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wefetch.ai/
coverage:
  checked: '2026-11-29'
  detail: Homepage and docs are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://wefetch.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: WeFetch AI Corp provides an AI‑agentic shopping barcode engine that maps natural‑language product queries to precise GTIN barcodes. With over 84 million GTIN records, the platform offers five core capabilities – Resolve, Verify, Locate, Identify and Prove – via dedicated services such as gtinfetch.ai, identifyfetch.ai and rco.wefetch.ai. It serves AI agents, brands, and shoppers, delivering barcode precision without analytics or advertising, and operates under a strict privacy policy.
layout: provider
modified: '2026-11-29'
name: WeFetch AI
nav: Providers
network: true
overview: WeFetch AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Barcodes, Shopping, GTIN, and Agents.
random_paper: 29
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 13.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WeFetch AI Domain Security
  slug: wefetch-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: WeFetch AI Vulnerability Disclosure
  slug: wefetch-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wefetch-ai
tags:
- Artificial Intelligence
- Barcodes
- Shopping
- GTIN
- Agents
website: https://wefetch.ai/
---

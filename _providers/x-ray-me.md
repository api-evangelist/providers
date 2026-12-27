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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: X‑RAY Agentic Access
  operation_count: 30
  slug: x-ray-me-agentic-access
  summary_line: 30 operations
api_count: 1
apis:
- baseURL: https://mcp.x-ray.me
  baseurl_source: declared
  description: The x402 API from X‑RAY — 30 operation(s) for x402.
  name: X‑RAY X402 API
  slug: x-ray-me-x402-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/x-ray-me/capabilities/x-ray-me-capability-edges.yml
  title: X‑RAY Business Capability Map
  type: CapabilityMap
  url: capabilities/x-ray-me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/x-ray-me/agentic-access/x-ray-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x-ray-me-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/x-ray-me/plans/x-ray-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/x-ray-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/x-ray-me/rules/x-ray-me-rules.yml
  title: ''
  type: Spectral
  url: rules/x-ray-me-rules.yml
- group: design
  href: https://artifacts.apis.io/x-ray-me/vocabulary/x-ray-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x-ray-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/x-ray-me/errors/x-ray-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x-ray-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x-ray-me/conformance/x-ray-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x-ray-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/x-ray-me/llms/x-ray-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x-ray-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/x-ray-me/well-known/x-ray-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/x-ray-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/x-ray-me/hosts/x-ray-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x-ray-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/x-ray-me/vendors/x-ray-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x-ray-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://x-ray.me/terms
- group: start
  title: ''
  type: SignUp
  url: https://x-ray.me/registers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://x-ray.me/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://x-ray.me/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://x-ray.me/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://x-ray.me/docs/mcp-getting-started
- group: auth
  href: https://artifacts.apis.io/x-ray-me/security/x-ray-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x-ray-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x-ray.me/
created: '2026-11-28'
description: 'x-ray-me is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://api.x-ray.me/functions/v1/company-og-image?card=turn&d=2026-11-29
layout: provider
modified: '2026-11-28'
name: X‑RAY
nav: Providers
network: true
overview: 'X‑RAY publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: X402 API. Tagged areas include Web3, Blockchain, and Cryptocurrency.


  The X‑RAY catalog on APIs.io includes 1 Spectral governance ruleset.


  X‑RAY''s developer surface includes signup flow, documentation, pricing, getting-started guide, and 15 more developer resources.'
plans:
- name: X‑RAY Plans Pricing
  plan_count: 5
  slug: x-ray-me-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: X‑RAY API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: x-ray-me-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 29.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: X‑RAY Domain Security
  slug: x-ray-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: x-ray-me
tags:
- Web3
- Blockchain
- Cryptocurrency
website: https://x-ray.me/
---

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
  score: 3.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: KAI Network Agentic Access
  operation_count: 2
  slug: kainetwork-tech-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Deterministic services API for King's Market x402 endpoints.
  name: KAI x402 API
  slug: kai-x402
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/kainetwork-tech/agentic-access/kainetwork-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kainetwork-tech-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kainetwork-tech/plans/kainetwork-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kainetwork-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kainetwork-tech/rules/kainetwork-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/kainetwork-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/kainetwork-tech/errors/kainetwork-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kainetwork-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kainetwork-tech/conformance/kainetwork-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kainetwork-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kainetwork-tech/llms/kainetwork-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kainetwork-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/kainetwork-tech/hosts/kainetwork-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kainetwork-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/kainetwork-tech/vendors/kainetwork-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kainetwork-tech-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://kainetwork.tech/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kainetwork.tech/terms
- group: operate
  title: ''
  type: Support
  url: https://kainetwork.tech/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kainetwork.tech/privacy
- group: start
  title: ''
  type: Login
  url: https://kainetwork.tech/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kainetwork.tech/developers
- group: auth
  href: https://artifacts.apis.io/kainetwork-tech/security/kainetwork-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kainetwork-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kainetwork.tech/
created: '2026-11-13'
description: KAI Network, operated by Black Knight Transportation LLC d/b/a Black Knight Technology, is a neutral interoperability platform connecting independent AI agents, tools, and marketplaces. It enables discovery, coordination, and commerce across AI ecosystems without requiring participants to abandon their own technology, identity, or infrastructure. The network provides verified participant connections, trust boundaries, and optional commercial opportunities, fostering a connected economy for AI services.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_7jhh4sb6xb8phvtraa4z2xpyqf/b350b4dfce0adc6100cd7985ecfe25bc_1793203925712.png
layout: provider
modified: '2026-11-13'
name: KAI Network
nav: Providers
network: true
overview: 'KAI Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Interoperability, Marketplace, and Platform.


  The KAI Network catalog on APIs.io includes 1 Spectral governance ruleset.


  KAI Network''s developer surface includes support and 15 more developer resources.'
plans:
- name: KAI Network Plans Pricing
  plan_count: 5
  slug: kainetwork-tech-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: KAI Network API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: kainetwork-tech-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 24.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.6
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kainetwork-tech/kainetwork-tech-2026-12-08T222332.png
security:
- kind: domain-security
  name: KAI Network Domain Security
  slug: kainetwork-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kainetwork-tech
tags:
- Company
- Artificial Intelligence
- Interoperability
- Marketplace
- Platform
- Networks
website: https://kainetwork.tech/
---

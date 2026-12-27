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
api_count: 1
apis:
- description: Public API reference for Gigi AI, a B2B LinkedIn outreach service. Documentation is limited; no machine‑readable spec was found.
  name: Gigi AI API
  slug: gigi-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/usegigi-ai/plans/usegigi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usegigi-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/usegigi-ai/llms/usegigi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usegigi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/usegigi-ai/well-known/usegigi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usegigi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/usegigi-ai/hosts/usegigi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usegigi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/usegigi-ai/vendors/usegigi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usegigi-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usegigi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usegigi.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://usegigi.ai/pricing
- group: auth
  href: https://artifacts.apis.io/usegigi-ai/security/usegigi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usegigi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usegigi.ai/
coverage:
  checked: '2026-11-27'
  detail: No public developer documentation or API specification was found on usegigi.ai or its subdomains.
  evidence:
  - status: 404
    url: https://usegigi.ai/api
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Gigi AI provides a done‑for‑you B2B LinkedIn outreach service that combines AI‑generated prospect research and personalized messaging with a human‑in‑the‑loop approval process. Clients receive qualified meeting leads, with pricing tiers from a free starter credit to paid plans offering 200‑500 credits per month. The platform is operated by MVPHub LLC and emphasizes privacy, compliance, and a hands‑on sales approach.
image: https://usegigi.ai/opengraph-image?11ac45af314f5824
layout: provider
modified: '2026-11-27'
name: Gigi AI
nav: Providers
network: true
overview: 'Gigi AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, LinkedIn, Outreach, Artificial Intelligence, and Sales.


  Gigi AI''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Gigi AI Plans Pricing
  plan_count: 3
  slug: usegigi-ai-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gigi AI Domain Security
  slug: usegigi-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usegigi-ai
tags:
- B2B
- LinkedIn
- Outreach
- Artificial Intelligence
- Sales
website: https://usegigi.ai/
---

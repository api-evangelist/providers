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
  band: human-only
  dimensions:
    agent_card: flavored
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Quotalis AI search visibility monitoring
  name: Quotalis API
  slug: quotalis-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/quotalis-app/plans/quotalis-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quotalis-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quotalis-app/llms/quotalis-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quotalis-app-llms.txt
- group: other
  href: https://artifacts.apis.io/quotalis-app/a2a/quotalis-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/quotalis-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/quotalis-app/well-known/quotalis-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quotalis-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/quotalis-app/hosts/quotalis-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quotalis-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/quotalis-app/vendors/quotalis-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quotalis-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quotalis.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quotalis.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://quotalis.app/pricing
- group: auth
  href: https://artifacts.apis.io/quotalis-app/security/quotalis-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotalis-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quotalis.app/
created: '2026-11-22'
description: Quotalis provides AI search visibility monitoring, helping brands understand how they are mentioned and cited in answers from AI engines like ChatGPT, Claude, Gemini, and Perplexity. The service offers free AI‑readiness audits of public websites, detailed reports on AI recommendations, and paid plans for ongoing monitoring and remediation guidance. It emphasizes privacy, does not store plain‑text passwords, and processes payments via a merchant of record. Users can submit product URLs and keywords to receive AI recommendation insights without needing an account for the free check.
layout: provider
modified: '2026-11-22'
name: Quotalis
nav: Providers
network: true
overview: 'Quotalis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Product visibility and AI measurement.


  Quotalis'' developer surface includes pricing and 10 more developer resources.'
plans:
- name: Quotalis Plans Pricing
  plan_count: 1
  slug: quotalis-app-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quotalis Domain Security
  slug: quotalis-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: quotalis-app
tags:
- Product visibility
- AI measurement
website: https://quotalis.app/
---

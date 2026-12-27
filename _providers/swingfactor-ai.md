---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/swingfactor-ai/plans/swingfactor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swingfactor-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/swingfactor-ai/llms/swingfactor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swingfactor-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/swingfactor-ai/well-known/swingfactor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swingfactor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/swingfactor-ai/hosts/swingfactor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swingfactor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/swingfactor-ai/vendors/swingfactor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swingfactor-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/swingfactor-ai/security/swingfactor-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swingfactor-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swingfactor-ai/security/swingfactor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swingfactor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swingfactor.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://swingfactor.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://swingfactor.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swingfactor.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swingfactor.ai/legal/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://swingfactor.ai/legal/security
- group: operate
  title: ''
  type: Support
  url: https://swingfactor.ai/help
- group: operate
  title: ''
  type: Contact
  url: https://swingfactor.ai/contact
created: '2026-11-25'
description: SwingFactor is a decision analysis platform that helps organisations and public users model complex decisions by breaking them into claims, evidence, and uncertain numbers. It offers a free read‑only mode and paid plans with a seven‑day trial, runs in the browser, and stores data in London. Published by AKdev Ltd in Scotland, it integrates AI providers for analysis while keeping user data private.
image: https://swingfactor.ai/opengraph-image?b43f77e2ae07c2bb
layout: provider
modified: '2026-11-25'
name: SwingFactor
nav: Providers
network: true
overview: 'SwingFactor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Decision Analysis, Artificial Intelligence, Software-as-a-Service, and Scotland.


  SwingFactor''s developer surface includes documentation, pricing, support, and 12 more developer resources.'
plans:
- name: SwingFactor Plans Pricing
  plan_count: 3
  slug: swingfactor-ai-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 20.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SwingFactor Domain Security
  slug: swingfactor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SwingFactor Vulnerability Disclosure
  slug: swingfactor-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: swingfactor-ai
tags:
- Company
- Decision Analysis
- Artificial Intelligence
- Software-as-a-Service
- Scotland
website: https://swingfactor.ai/
---

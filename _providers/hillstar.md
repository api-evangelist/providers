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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://hillstar.ai/ai-safety
- group: design
  href: https://artifacts.apis.io/hillstar/conformance/hillstar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hillstar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hillstar/llms/hillstar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hillstar-llms.txt
- group: auth
  href: https://artifacts.apis.io/hillstar/well-known/hillstar-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hillstar-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/hillstar/well-known/hillstar-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hillstar-app-security.txt
- group: agent
  href: https://artifacts.apis.io/hillstar/well-known/hillstar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hillstar-well-known.yml
- group: other
  href: https://artifacts.apis.io/hillstar/hosts/hillstar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hillstar-hosts.yml
- group: other
  href: https://artifacts.apis.io/hillstar/vendors/hillstar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hillstar-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hillstar.ai/
- group: company
  title: ''
  type: Website
  url: https://hillstar.ai/
- group: auth
  href: https://artifacts.apis.io/hillstar/security/hillstar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hillstar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hillstar/security/hillstar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hillstar-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://hillstar.ai/news
- group: start
  title: ''
  type: Login
  url: https://app.hillstar.ai/
- group: auth
  title: ''
  type: Security
  url: https://hillstar.ai/ai-safety
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hillstar.ai/
- group: operate
  title: ''
  type: FAQ
  url: https://hillstar.ai/faq
- group: other
  title: ''
  type: Leadership
  url: https://hillstar.ai/our-team
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hillstar-ai/
- group: other
  title: ''
  type: Email
  url: mailto:info@hillstar.ai
created: '2026-12-16'
description: 'HillStar provides procurement intelligence for energy and infrastructure: an AI-assisted platform paired with experienced procurement professionals that helps utilities, power and energy companies, hyperscalers and supply-chain teams develop, launch and evaluate complex RFx events. It covers sourcing strategy and requirements, building the solicitation package, technical, commercial and pricing evaluation of vendor bids, and award scenario optimization, shortening multi-year procurement toward weeks. Y Combinator-backed and based in San Francisco; the hosted application is at app.hillstar.ai. No public API is advertised.'
image: https://hillstar.ai/_ploy_static/favicon-f3236a5db0d4c35a6fd3c5a890ef761608746e3401b5ba884d528dbccc09104a.png
layout: provider
modified: '2026-12-16'
name: HillStar
nav: Providers
network: true
overview: 'HillStar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Energy, Utilities, and Infrastructure.


  HillStar''s developer surface includes documentation, engineering blog, FAQ, and 17 more developer resources.'
plans:
- name: HillStar Plans Pricing
  plan_count: 0
  slug: hillstar-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: HillStar Rate Limits
  slug: hillstar-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 13.2
      score: 14.0
      weight: 0.15
    base: 15.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.6
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HillStar Domain Security
  slug: hillstar-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: HillStar Trust Center
  slug: hillstar-trust-center
  summary_line: SOC 2
slug: hillstar
tags:
- Company
- Procurement
- Energy
- Utilities
- Infrastructure
- RFP
- Vendor Evaluation
- Artificial Intelligence
- Supply Chain
website: https://hillstar.ai/
---

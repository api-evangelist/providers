---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
api_count: 1
apis:
- description: The AI Dialer docs say Domu exposes an attempt-log API that other dialers and manual-call systems use to write their contact attempts in and read the running frequency count out before dialing. The sa
  name: Domu AI Dialer API
  slug: domu-ai-dialer-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/domu-technology-inc/lifecycle/domu-technology-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/domu-technology-inc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/domu-technology-inc/conformance/domu-technology-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domu-technology-inc-conformance.yml
- group: other
  href: https://artifacts.apis.io/domu-technology-inc/hosts/domu-technology-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/domu-technology-inc-hosts.yml
- group: build
  href: https://artifacts.apis.io/domu-technology-inc/integrations/domu-technology-inc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/domu-technology-inc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/domu-technology-inc/vendors/domu-technology-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/domu-technology-inc-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://domu.ai/
- group: auth
  href: https://artifacts.apis.io/domu-technology-inc/security/domu-technology-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domu-technology-inc-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://domu.ai/products/ai-dialer/docs
- group: company
  title: ''
  type: Blog
  url: https://domu.ai/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.domu.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.domu.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.domu.ai/
- group: operate
  title: ''
  type: Support
  url: https://domu.ai/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://domu.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://domu.ai/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/domu-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/domu_ai
created: '2026-12-15'
description: Domu (legal entity Domu Technology, Inc., a Y Combinator company founded in 2024 and based in San Francisco) builds AI voice and omnichannel agents for financial services. Banks, lenders, BNPL providers and insurers use Domu to run collections, payments, originations, renewals and resolutions in auditable conversations, with products including an AI Dialer with a compliance policy engine (consent, calling windows, frequency limits and an attempt-log API), AI personas, omnichannel outreach and an intelligence layer.
image: https://framerusercontent.com/assets/8sEkvL3Dp5sl3pkBrca1yJ15Y.png
layout: provider
modified: '2026-12-15'
name: Domu
nav: Providers
network: true
overview: 'Domu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice AI, Collection, and Financial Services.


  Domu''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
plans:
- name: Domu Plans Pricing
  plan_count: 0
  slug: domu-technology-inc-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Domu Rate Limits
  slug: domu-technology-inc-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 17.9
      score: 19.4
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.85
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 14.3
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
  previous_composite: 16.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Domu Authentication
  slug: domu-technology-inc-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Domu Domain Security
  slug: domu-technology-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: domu-technology-inc
tags:
- Company
- Artificial Intelligence
- Voice AI
- Collection
- Financial Services
- Compliance
- Fintech
- Y Combinator
website: https://domu.ai/
---

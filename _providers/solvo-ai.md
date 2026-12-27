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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solvo.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/solvo-ai/plans/solvo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solvo-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/solvo-ai/security/solvo-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solvo-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.solvo.ai/trust
- group: auth
  href: https://artifacts.apis.io/solvo-ai/security/solvo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solvo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solvo.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.solvo.ai/insights.html
- group: company
  title: ''
  type: About
  url: https://www.solvo.ai/about.html
- group: company
  title: ''
  type: Careers
  url: https://www.solvo.ai/careers.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solvo.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solvo.ai/privacy.html
- group: commercial
  href: https://artifacts.apis.io/solvo-ai/terms/solvo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solvo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solvo-ai/privacy/solvo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solvo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solvo-ai/compliance/solvo-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solvo-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/solvo-ai/eligibility/solvo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solvo-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/solvo-ai/data-license/solvo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solvo-ai-data-license.yml
created: '2026-07-17'
description: Solvo.ai is a revenue-orchestration company building the decision layer for revenue management in container logistics. Its live pricing engine ingests market rates, capacity manifests, booking history, port congestion, customer behaviour and contract terms, then uses models trained on tens of millions of historical bookings to produce a ranked, capacity-aware rate recommendation per lane, equipment type and segment. Trade managers accept, adjust or override these recommendations on Solvo's Decision HUB, and every decision feeds back as training signal through a bidirectional integration with the carrier's commercial stack. Founded in 2021 and backed by Speedinvest, Solvo positions itself as the only proven, live pricing engine built specifically for container shipping, with one of the world's top carriers in production. This profile was added to the API Evangelist network as a Speedinvest portfolio company; Solvo currently publishes a marketing and insights site only, with no
  public API, developer documentation, SDKs or specifications.
image: https://www.solvo.ai/solvo-webclip.png
layout: provider
modified: '2026-07-21'
name: Solvo.ai
nav: Providers
network: true
overview: 'Solvo.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Container Shipping, Revenue Management, and Dynamic Pricing.


  Solvo.ai''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Solvo.ai Plans Pricing
  plan_count: 3
  slug: solvo-ai-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solvo-ai/solvo-ai-2026-09-02T160146.png
security:
- kind: domain-security
  name: Solvo.ai Domain Security
  slug: solvo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Solvo.ai Trust Center
  slug: solvo-ai-trust-center
  summary_line: ISO 27001, GDPR
slug: solvo-ai
tags:
- Company
- Logistics
- Container Shipping
- Revenue Management
- Dynamic Pricing
- Freight
- Artificial Intelligence
- Supply Chain
website: https://www.solvo.ai/
---

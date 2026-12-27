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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/earnix/security/earnix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earnix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://earnix.com/
- group: company
  title: ''
  type: Blog
  url: https://earnix.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://earnix.com/support-portal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://earnix.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://earnix.com/why-earnix/how-we-do-it/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://earnix.com/why-earnix/how-we-do-it/trust-center/
- group: other
  href: https://artifacts.apis.io/earnix/privacy/earnix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/earnix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/earnix/compliance/earnix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/earnix-compliance.yml
created: '2026-07-17'
description: Earnix provides an AI orchestration system (Earnix AIOS) purpose-built for insurance and banking decisioning. The platform unifies pricing, an enterprise rating engine, automated underwriting, and real-time customer engagement so insurers and financial institutions can price smarter, underwrite faster, and engage customers better. Earnix serves 100+ leading insurers worldwide, processing billions of transactions annually and compressing rate creation from months to days. Earnix is a portfolio company of Insight Partners. This profile was enriched by the API Evangelist pipeline; Earnix is an enterprise B2B vendor with no public self-serve developer portal or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/earnix.png
layout: provider
modified: '2026-07-18'
name: Earnix
nav: Providers
network: true
overview: 'Earnix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Pricing, and Ratings.


  Earnix''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.16
      facet: regulatory
      mean: 16.6
      score: 8.9
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/earnix/earnix-2026-07-25T212659.png
security:
- kind: domain-security
  name: Earnix Domain Security
  slug: earnix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Earnix Trust Center
  slug: earnix-trust-center
  summary_line: SOC 2 Type II, ISO 27001, ISO 27701, ISO 27017, ISO 27018, ISO 22301, CSA STAR, FSQS, GDPR
slug: earnix
tags:
- Company
- Insurance
- Insurtech
- Pricing
- Ratings
- Underwriting
- Banking
- Financial Services
- Decisioning
- Artificial Intelligence
website: https://earnix.com/
---

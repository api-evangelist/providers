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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/podqi/security/podqi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podqi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podqi.com
- group: company
  title: ''
  type: Blog
  url: https://podqi.com/blog
- group: operate
  title: ''
  type: Support
  url: https://podqi.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://podqi.com/privacy
- group: other
  href: https://artifacts.apis.io/podqi/privacy/podqi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/podqi-privacy-policy.yml
created: '2026-07-17'
description: Podqi is an AI-native intellectual property and brand protection platform that automatically detects and removes brand infringements across digital platforms. It scans major marketplaces, storefronts, and domains for counterfeit listings, stolen imagery, fake products, and copycat sites, then packages evidence and files takedowns at scale with minimal human intervention. The company reports roughly 95% AI automation with same-day detection and an average resolution time of about 1.2 days, and also operates Brandsweep.ai, a free public brand-protection scanning tool. Podqi serves brand owners, entertainment and creative companies, e-commerce sellers, and law firms. It was surfaced as a portfolio company of General Catalyst and added to the API Evangelist network; as of this enrichment pass Podqi publishes no public API, developer documentation, or SDK surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podqi.png
layout: provider
modified: '2026-07-20'
name: Podqi
nav: Providers
network: true
overview: 'Podqi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brand Protection, Intellectual Property, Anti-Counterfeiting, and Artificial Intelligence.


  Podqi''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/podqi/podqi-2026-09-02T151630.png
security:
- kind: domain-security
  name: Podqi Domain Security
  slug: podqi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podqi
tags:
- Company
- Brand Protection
- Intellectual Property
- Anti-Counterfeiting
- Artificial Intelligence
- Trust and Safety
- E-Commerce
- Content Enforcement
website: https://podqi.com
---

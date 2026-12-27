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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/vestiairecollective/security/vestiairecollective-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vestiairecollective-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vestiairecollective.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/vestiairecollective/security/vestiairecollective-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vestiairecollective-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vestiairecollective.com/
created: '2026-07-17'
description: Vestiaire Collective is a global online marketplace for pre-owned luxury and designer fashion, founded in Paris in 2009. The platform lets members buy and sell authenticated second-hand clothing, bags, shoes, watches, and accessories, with in-house physical authentication and quality control on higher-value items and a mission centered on circular fashion and sustainable consumption. It operates a consumer marketplace across web and mobile apps in dozens of countries. It is backed by Balderton Capital among other investors. This API Evangelist profile was added as a VC-portfolio lead; enrichment probes found no public developer/API program, but did verify the company's published security disclosure surface and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vestiairecollective.png
layout: provider
modified: '2026-07-21'
name: vestiairecollective
nav: Providers
network: true
overview: vestiairecollective is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Luxury, Marketplace, and Resale.
random_paper: 38
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vestiairecollective/vestiairecollective-2026-09-02T165825.png
security:
- kind: domain-security
  name: vestiairecollective Domain Security
  slug: vestiairecollective-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: vestiairecollective Vulnerability Disclosure
  slug: vestiairecollective-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vestiairecollective
tags:
- Company
- Fashion
- Luxury
- Marketplace
- Resale
- E-Commerce
- Circular Economy
- Secondhand
website: https://www.vestiairecollective.com/
---

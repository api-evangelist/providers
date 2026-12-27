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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to LF Decentralized Trust blockchain frameworks, ledger APIs, and identity tools.
  name: LF Decentralized Trust API
  slug: lf-decentralized-trust-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lf-decentralized-trust/plans/lf-decentralized-trust-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lf-decentralized-trust-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lf-decentralized-trust/rate-limits/lf-decentralized-trust-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lf-decentralized-trust-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lf-decentralized-trust/finops/lf-decentralized-trust-finops.yml
  title: ''
  type: FinOps
  url: finops/lf-decentralized-trust-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.lfdecentralizedtrust.org/
- group: auth
  href: https://artifacts.apis.io/lf-decentralized-trust/security/lf-decentralized-trust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lf-decentralized-trust-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lfdecentralizedtrust
- group: docs
  title: LF Decentralized Trust Documentation
  type: Documentation
  url: https://www.lfdecentralizedtrust.org/projects
- group: build
  title: LF Decentralized Trust GitHub
  type: GitHubOrg
  url: https://github.com/hyperledger
- group: other
  title: LF Decentralized Trust Projects
  type: Projects
  url: https://www.lfdecentralizedtrust.org/projects
- group: company
  title: ''
  type: Blog
  url: https://www.lfdecentralizedtrust.org/blog/rss.xml
created: '2026-03-16'
description: LF Decentralized Trust, formerly Hyperledger, is a Linux Foundation project umbrella for enterprise blockchain, distributed ledger technology, and decentralized identity solutions. It hosts frameworks like Hyperledger Fabric, Besu, and Aries for building secure, interoperable enterprise blockchain applications.
finops:
- has_sources: false
  method: generated
  name: LF Decentralized Trust Finops
  primary_unit: request
  service_category: API
  slug: lf-decentralized-trust-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lf-decentralized-trust.png
layout: provider
modified: '2026-04-28'
name: LF Decentralized Trust
nav: Providers
network: true
overview: 'LF Decentralized Trust is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Decentralized Identity, Distributed Ledger, and Linux Foundation.


  LF Decentralized Trust''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: LF Decentralized Trust Plans Pricing
  plan_count: 3
  slug: lf-decentralized-trust-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: LF Decentralized Trust Rate Limits
  slug: lf-decentralized-trust-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lf-decentralized-trust/lf-decentralized-trust-2026-06-20T184450.png
security:
- kind: domain-security
  name: LF Decentralized Trust Domain Security
  slug: lf-decentralized-trust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lf-decentralized-trust
tags:
- Blockchain
- Decentralized Identity
- Distributed Ledger
- Linux Foundation
website: https://www.lfdecentralizedtrust.org/
---

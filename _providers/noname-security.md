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
  - '{''url'': ''https://nonamesecurity.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.akamai.com/products/api-security — a different registrable domain (nonamesecurity.com -> akamai.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 4
apis:
- description: The Noname API Security Platform provides comprehensive API security through discovery, posture management, runtime protection, and active testing. It discovers all APIs across the organization, detec
  name: Noname API Security Platform
  slug: api-security-platform
- description: Noname API Discovery provides complete visibility into all APIs across an organization, including managed, unmanaged, shadow, and legacy APIs. It automatically catalogs APIs, classifies sensitive data
  name: Noname API Discovery
  slug: api-discovery
- description: Noname Runtime Protection uses AI and machine learning to detect and block API attacks in real time, including data leakage, policy violations, suspicious behavior, and targeted attacks on APIs.
  name: Noname Runtime Protection
  slug: runtime-protection
- description: Noname Active Testing enables organizations to test APIs for vulnerabilities and misconfigurations before they reach production, integrating into CI/CD pipelines for shift-left API security testing.
  name: Noname Active Testing
  slug: active-testing
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/noname-security/plans/noname-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noname-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/noname-security/rate-limits/noname-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noname-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noname-security/finops/noname-security-finops.yml
  title: ''
  type: FinOps
  url: finops/noname-security-finops.yml
- group: other
  title: Akamai
  type: ParentCompany
  url: https://apis.io/providers/akamai/
- group: auth
  href: https://artifacts.apis.io/noname-security/security/noname-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noname-security-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nonamesec
- group: company
  title: ''
  type: Website
  url: https://nonamesecurity.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nonamesecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://nonamesecurity.com/blog
- group: company
  title: ''
  type: About
  url: https://nonamesecurity.com/company
- group: company
  title: ''
  type: Partners
  url: https://nonamesecurity.com/partners
- group: build
  title: ''
  type: Integrations
  url: https://nonamesecurity.com/integrations
- group: start
  title: ''
  type: Login
  url: https://app.nonamesecurity.com/
- group: operate
  title: ''
  type: Contact
  url: https://nonamesecurity.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nonamesecurity/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/NonameSecurity
created: '2026-03-26'
description: Noname Security (acquired by Akamai in 2024) is an API security platform that provides complete API discovery, posture management, runtime protection, and active testing capabilities. The platform helps organizations discover all APIs including shadow and rogue APIs, detect misconfigurations and vulnerabilities, and protect against API-based attacks across their entire API estate.
finops:
- has_sources: false
  method: generated
  name: Noname Security Finops
  primary_unit: request
  service_category: API
  slug: noname-security-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noname-security.png
layout: provider
modified: '2026-04-28'
name: Noname Security
nav: Providers
network: true
overview: 'Noname Security is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Discovery, API Security, API Testing, Developer Tools, and Posture Management.


  Noname Security''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Noname Security Plans Pricing
  plan_count: 3
  slug: noname-security-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Noname Security Rate Limits
  slug: noname-security-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noname-security/noname-security-2026-06-20T190402.png
security:
- kind: domain-security
  name: Noname Security Domain Security
  slug: noname-security-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: noname-security
tags:
- API Discovery
- API Security
- API Testing
- Developer Tools
- Posture Management
- Runtime Protection
- Shadow APIs
website: https://nonamesecurity.com
---

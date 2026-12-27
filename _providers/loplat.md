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
api_count: 1
apis:
- description: Loplat provides location-based services API documented at the developer portal.
  name: Loplat API
  slug: loplat-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/loplat/vendors/loplat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loplat-vendors.yml
- group: agent
  href: https://artifacts.apis.io/loplat/llms/loplat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loplat-llms.txt
- group: other
  href: https://artifacts.apis.io/loplat/hosts/loplat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loplat-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.loplat.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loplat.com/eula/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.loplat.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://developers.loplat.com/
- group: auth
  href: https://artifacts.apis.io/loplat/security/loplat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loplat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loplat.com
created: '2026-12-06'
description: Loplat provides indoor and outdoor location‑recognition technology based on a Wi‑Fi fingerprint method, offering a nationwide infrastructure of about 700,000 points of interest. It sells location‑based data and services—including real‑time marketing, visitor journey analysis, and a location‑as‑a‑service platform—to brands and businesses that need to understand and target offline customer behavior.
image: https://www.loplat.com/images/loplat-logo.png
layout: provider
modified: '2026-12-06'
name: Loplat
nav: Providers
network: true
overview: 'Loplat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Location Based Services, Indoor Positioning, Marketing, DMP, and LaaS.


  Loplat''s developer surface includes documentation and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loplat/loplat-2026-12-08T225324.png
security:
- kind: domain-security
  name: Loplat Domain Security
  slug: loplat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: loplat
tags:
- Location Based Services
- Indoor Positioning
- Marketing
- DMP
- LaaS
website: https://www.loplat.com
---

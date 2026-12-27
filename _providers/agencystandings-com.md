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
- description: Agency Standings provides a platform to rank and showcase ecommerce agencies.
  name: Agency Standings API
  slug: agency-standings-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/agencystandings-com/llms/agencystandings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agencystandings-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agencystandings-com/hosts/agencystandings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agencystandings-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agencystandings-com/vendors/agencystandings-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agencystandings-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agencystandings.com/privacy
- group: auth
  href: https://artifacts.apis.io/agencystandings-com/security/agencystandings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agencystandings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agencystandings.com/
- group: other
  href: https://artifacts.apis.io/agencystandings-com/privacy/agencystandings-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agencystandings-com-privacy-policy.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.agencystandings.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Agency Standings is a curated platform that ranks and showcases ecommerce agencies based on real client results, testimonials, and published work. It provides rankings across various categories such as Shopify, CRO, and full‑service agencies, offering insights into agency performance, methodology, and case studies. Users can explore agency profiles, industry-specific rankings, and detailed case files to find the right partner for their ecommerce projects.
image: https://agencystandings.com/og-image.png
layout: provider
modified: '2026-10-31'
name: Agency Standings
nav: Providers
network: true
overview: Agency Standings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Agency, Rankings, Marketplace, and B2B.
random_paper: 6
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agencystandings-com/agencystandings-com-2026-12-08T091524.png
security:
- kind: domain-security
  name: Agency Standings Domain Security
  slug: agencystandings-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agencystandings-com
tags:
- E-Commerce
- Agency
- Rankings
- Marketplace
- B2B
website: https://agencystandings.com/
---

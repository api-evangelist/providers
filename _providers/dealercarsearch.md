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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/dealercarsearch/hosts/dealercarsearch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dealercarsearch-hosts.yml
- group: auth
  href: https://artifacts.apis.io/dealercarsearch/security/dealercarsearch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealercarsearch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dealercarsearch.com/
- group: operate
  title: ''
  type: Support
  url: https://dealercarsearch.com/support
- group: company
  title: ''
  type: Blog
  url: https://dealercarsearch.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dealercarsearch.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dealercarsearch.com/privacy-policy
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider’s API or documentation hosts.
  evidence:
  - status: 404
    url: https://api.dealercarsearch.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: DealerCarSearch provides a digital platform for car dealerships to manage inventory, leads, and customer communications. Their services include mobile‑first website creation, integrated lead management, advertising management, and tools for vehicle evaluation and reputation management. The company emphasizes streamlined workflows, real‑time data syncing, and support for payment processing, aiming to help dealers increase sales and improve online presence.
image: https://dealercarsearch.com/images/og-social-logo-dark.png
layout: provider
modified: '2026-11-16'
name: DealerCarSearch
nav: Providers
network: true
overview: 'DealerCarSearch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Lead Management, Web Design, and Marketing.


  DealerCarSearch''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: DealerCarSearch Domain Security
  slug: dealercarsearch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dealercarsearch
tags:
- Company
- Automotive
- Lead Management
- Web Design
- Marketing
website: https://dealercarsearch.com/
---

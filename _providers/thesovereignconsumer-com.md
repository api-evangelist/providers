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
  href: https://artifacts.apis.io/thesovereignconsumer-com/hosts/thesovereignconsumer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thesovereignconsumer-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/thesovereignconsumer-com/security/thesovereignconsumer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesovereignconsumer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thesovereignconsumer.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thesovereignconsumer.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thesovereignconsumer.com/terms-of-service.html
- group: operate
  title: ''
  type: Support
  url: https://thesovereignconsumer.com/customer-support.html
coverage:
  checked: '2026-11-26'
  detail: No public API contract or documentation was found; attempts to fetch common OpenAPI endpoints returned 404.
  evidence:
  - status: 404
    url: https://api.thesovereignconsumer.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-26'
description: The Sovereign Consumer (soco) is a platform that empowers users to take control of their data privacy. It provides an anonymous identity wallet, allowing users to securely store encrypted IDs and share preferences with brands without revealing personal information. Users can earn rewards in dollars or Bitcoin by matching their privacy preferences with compliant sellers. The service includes a mobile app, a web portal, and tools for managing data deletion requests and support.
layout: provider
modified: '2026-11-26'
name: The Sovereign Consumer
nav: Providers
network: true
overview: 'The Sovereign Consumer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Privacy, Identity Wallet, and Bitcoin.


  The Sovereign Consumer''s developer surface includes support and 5 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 7.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.16
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Sovereign Consumer Domain Security
  slug: thesovereignconsumer-com-domain-security
  summary_line: TLSv1.3
slug: thesovereignconsumer-com
tags:
- Privacy
- Identity Wallet
- Bitcoin
website: https://thesovereignconsumer.com/
---

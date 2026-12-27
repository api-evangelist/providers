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
  href: https://artifacts.apis.io/agentcommerceexchange-com/overlays/agentcommerceexchange-com-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/agentcommerceexchange-com-openapi-overlay.yml
- group: other
  href: https://artifacts.apis.io/agentcommerceexchange-com/hosts/agentcommerceexchange-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentcommerceexchange-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentcommerceexchange-com/vendors/agentcommerceexchange-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentcommerceexchange-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentcommerceexchange-com/security/agentcommerceexchange-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentcommerceexchange-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentcommerceexchange.com/
- group: company
  title: ''
  type: Blog
  url: https://agentcommerceexchange.com/blog
- group: operate
  title: ''
  type: Support
  url: https://agentcommerceexchange.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentcommerceexchange.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentcommerceexchange.com/terms
- group: commercial
  href: https://artifacts.apis.io/agentcommerceexchange-com/terms/agentcommerceexchange-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentcommerceexchange-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentcommerceexchange-com/privacy/agentcommerceexchange-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentcommerceexchange-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentcommerceexchange-com/eligibility/agentcommerceexchange-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentcommerceexchange-com-eligibility.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI or other machine-readable contract was found on the provider's website.
  evidence:
  - status: 200
    url: https://agentcommerceexchange.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Agent Commerce Exchange (ACE) provides a managed service that audits and improves how search engines, answer engines, and AI assistants discover and interpret service business websites. It measures buyer-query discovery, fixes SEO/AEO gaps, verifies improvements, monitors regressions, and records changes in a public Value Ledger. The platform offers free visibility checks and aims to enhance online visibility without guaranteeing rankings.
layout: provider
modified: '2026-10-31'
name: Agent Commerce Exchange
nav: Providers
network: true
overview: 'Agent Commerce Exchange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Search, SEO, Artificial Intelligence, Visibility, and Services.


  Agent Commerce Exchange''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentcommerceexchange-com/agentcommerceexchange-com-2026-12-08T091612.png
security:
- kind: domain-security
  name: Agent Commerce Exchange Domain Security
  slug: agentcommerceexchange-com-domain-security
  summary_line: TLSv1.3
slug: agentcommerceexchange-com
tags:
- Search
- SEO
- Artificial Intelligence
- Visibility
- Services
website: https://agentcommerceexchange.com/
---

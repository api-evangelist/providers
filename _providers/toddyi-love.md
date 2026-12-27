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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: build
  href: https://artifacts.apis.io/toddyi-love/cli/toddyi-love-cli.yml
  title: ''
  type: CLI
  url: cli/toddyi-love-cli.yml
- group: operate
  href: https://artifacts.apis.io/toddyi-love/changelog/toddyi-love-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/toddyi-love-changelog.yml
- group: agent
  href: https://artifacts.apis.io/toddyi-love/well-known/toddyi-love-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toddyi-love-well-known.yml
- group: other
  href: https://artifacts.apis.io/toddyi-love/hosts/toddyi-love-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toddyi-love-hosts.yml
- group: other
  href: https://artifacts.apis.io/toddyi-love/vendors/toddyi-love-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toddyi-love-vendors.yml
- group: auth
  href: https://artifacts.apis.io/toddyi-love/security/toddyi-love-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toddyi-love-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toddyi.love/
- group: docs
  title: ''
  type: Documentation
  url: https://toddyi.love/docs/public/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toddyi.love/docs/public/terms.php?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toddyi.love/docs/public/privacy.php?lang=en
- group: operate
  title: ''
  type: Support
  url: https://toddyi.love/docs/public/support/faq.php?lang=en
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's site.
  evidence:
  - status: 200
    url: https://toddyi.love/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Toddyi is an AI‑powered personal assistant that helps you organise your schedule, learn new information, and tackle challenges. Available in 15 languages, it offers free features for managing work, life, and learning tasks, providing a seamless experience for users seeking productivity and knowledge support.
image: https://toddyi.love/docs/assets/v2.0.0/img/landing/og-en.jpg
layout: provider
modified: '2026-11-26'
name: Toddyi
nav: Providers
network: true
overview: 'Toddyi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Personal Assistant, Scheduler, and Multilingual.


  Toddyi''s developer surface includes CLI, changelog, documentation, support, and 7 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toddyi Domain Security
  slug: toddyi-love-domain-security
  summary_line: TLSv1.3
slug: toddyi-love
tags:
- Artificial Intelligence
- Productivity
- Personal Assistant
- Scheduler
- Multilingual
website: https://toddyi.love/
---

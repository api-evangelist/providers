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
- description: Developer portal for EZ@Work offering API access to business management features.
  name: EZ@Work API
  slug: ez-work-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ezatwork-com/hosts/ezatwork-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezatwork-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezatwork-com/vendors/ezatwork-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezatwork-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ezatwork.com/
- group: auth
  href: https://artifacts.apis.io/ezatwork-com/security/ezatwork-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezatwork-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ezatwork.com/
- group: company
  title: ''
  type: Blog
  url: https://ezatwork.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ezatwork.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ezatwork.com/privacy.html
coverage:
  checked: '2026-11-07'
  detail: Developer portal pages are rendered by Angular SPA, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://dev.ezatwork.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: EZ@Work provides an all‑in‑one business management platform for freelancers and small businesses, offering client, project, task, and time‑tracking tools, plus an AI assistant named Ezri. The web site showcases features, multilingual support, and demo access, emphasizing a connected workspace for everyday work.
layout: provider
modified: '2026-11-07'
name: EZ@Work
nav: Providers
network: true
overview: 'EZ@Work is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Management, Freelancers, Small Business, AI Assistant, and Project Management.


  EZ@Work''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 9.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EZ@Work Domain Security
  slug: ezatwork-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ezatwork-com
tags:
- Business Management
- Freelancers
- Small Business
- AI Assistant
- Project Management
website: https://ezatwork.com/
---

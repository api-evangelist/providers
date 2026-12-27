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
  href: https://artifacts.apis.io/ember-co/hosts/ember-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ember-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/ember-co/vendors/ember-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ember-co-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.starlingbank.com/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://starlingbank.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://www.starlingbank.com/security/disclosure/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.starlingbank.com/legal/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.starlingbank.com/media/
- group: company
  title: ''
  type: Blog
  url: https://www.starlingbank.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.starlingbank.com/
- group: auth
  href: https://artifacts.apis.io/ember-co/security/ember-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ember-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ember.co/
created: '2026-12-15'
description: Ember (Ember Digital Limited, now Ember by Starling Limited) was a UK accounting and tax fintech offering an all-in-one bookkeeping and HMRC-recognised digital tax platform for small business owners, backed by Anthemis. Starling Group agreed to acquire Ember in August 2025; the Ember platform at app.ember.co now states that Ember has closed down, joined forces with Starling and is permanently offline, directing users to Starling Accounting. ember.co redirects to Starling Bank's accounting page. No public API, developer portal or documentation was found.
image: https://www.starlingbank.com/images/1024x512/78030ad379/default-share-img.jpg
layout: provider
modified: '2026-12-15'
name: Ember
nav: Providers
network: true
overview: 'Ember is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Bookkeeping, Tax, and Small Business.


  Ember''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ember Domain Security
  slug: ember-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ember-co
tags:
- Company
- Accounting
- Bookkeeping
- Tax
- Small Business
- Fintech
- Acquired
website: https://ember.co/
---

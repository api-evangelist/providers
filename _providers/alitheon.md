---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/alitheon/authentication/alitheon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alitheon-authentication.yml
- group: agent
  href: https://artifacts.apis.io/alitheon/llms/alitheon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alitheon-llms.txt
- group: other
  href: https://artifacts.apis.io/alitheon/hosts/alitheon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alitheon-hosts.yml
- group: other
  href: https://artifacts.apis.io/alitheon/vendors/alitheon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alitheon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alitheon.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alitheon.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alitheon.com/docs/user-guide/9thid5p81kyai-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alitheon.com/
- group: auth
  href: https://artifacts.apis.io/alitheon/security/alitheon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alitheon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alitheon.com
- group: commercial
  href: https://artifacts.apis.io/alitheon/terms/alitheon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alitheon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alitheon/privacy/alitheon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alitheon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alitheon/eligibility/alitheon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alitheon-eligibility.yml
created: '2026-09-24'
description: Alitheon provides FeaturePrint®, an optical‑AI technology that creates a unique digital fingerprint of any physical object from a single photograph. It enables organizations to identify, authenticate, and trace items without labels, tags, or chips, serving sectors such as luxury goods, healthcare, automotive, government, and electronics.
image: https://www.alitheon.com/og-image.jpg
layout: provider
modified: '2026-09-24'
name: Alitheon
nav: Providers
network: true
overview: 'Alitheon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Authentication, Anti Counterfeit, Asset Management, Supply Chain, and Physical Identity.


  Alitheon''s developer surface includes authentication, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alitheon/alitheon-2026-10-11T093634.png
security:
- kind: authentication
  name: Alitheon Authentication
  slug: alitheon-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alitheon Domain Security
  slug: alitheon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alitheon
tags:
- Authentication
- Anti Counterfeit
- Asset Management
- Supply Chain
- Physical Identity
- Optical AI
website: https://alitheon.com
---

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
  href: https://artifacts.apis.io/vitrue/hosts/vitrue-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vitrue-hosts.yml
- group: other
  href: https://artifacts.apis.io/vitrue/vendors/vitrue-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vitrue-vendors.yml
- group: build
  href: https://artifacts.apis.io/vitrue/packages/vitrue-packages.yml
  title: ''
  type: SDKs
  url: packages/vitrue-packages.yml
- group: build
  href: https://artifacts.apis.io/vitrue/packages/vitrue-packages.yml
  title: ''
  type: Packages
  url: packages/vitrue-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/signin
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: start
  title: ''
  type: Sandbox
  url: https://www.oracle.com/cloud/console/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: start
  title: ''
  type: Login
  url: https://cloud.oracle.com/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oracle.com/database/free/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oracle.com/health/whats-new/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.oracle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: auth
  href: https://artifacts.apis.io/vitrue/security/vitrue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitrue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/us/solutions/social/vitrue/index.html
created: '2026-12-25'
description: Vitrue, now part of Oracle’s social media solutions, provides a platform for managing and optimizing social engagement across multiple channels. The service offers tools for content scheduling, audience analytics, and campaign performance tracking, enabling brands to streamline their social strategies. Integrated with Oracle’s broader suite, Vitrue helps enterprises deliver personalized experiences and measure ROI in real time.
layout: provider
modified: '2026-12-25'
name: Vitrue
nav: Providers
network: true
overview: 'Vitrue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Marketing, Analytics, Enterprise, and Oracle.


  Vitrue''s developer surface includes support, sandbox, pricing, getting-started guide, changelog, documentation, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 23.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 44.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vitrue Domain Security
  slug: vitrue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vitrue
tags:
- Social Media
- Marketing
- Analytics
- Enterprise
- Oracle
website: https://www.oracle.com/us/solutions/social/vitrue/index.html
---

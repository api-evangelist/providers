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
    cli: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation not machine-readable
  name: Medallia API
  slug: medallia-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.medallia.com/
- group: agent
  href: https://artifacts.apis.io/medallia/llms/medallia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medallia-llms.txt
- group: auth
  href: https://artifacts.apis.io/medallia/well-known/medallia-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/medallia-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/medallia/well-known/medallia-medallia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/medallia-medallia-security.txt
- group: agent
  href: https://artifacts.apis.io/medallia/well-known/medallia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medallia-well-known.yml
- group: other
  href: https://artifacts.apis.io/medallia/hosts/medallia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medallia-hosts.yml
- group: other
  href: https://artifacts.apis.io/medallia/vendors/medallia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medallia-vendors.yml
- group: build
  href: https://artifacts.apis.io/medallia/packages/medallia-packages.yml
  title: ''
  type: SDKs
  url: packages/medallia-packages.yml
- group: build
  href: https://artifacts.apis.io/medallia/packages/medallia-packages.yml
  title: ''
  type: Packages
  url: packages/medallia-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medallia.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.medallia.com/s/status
- group: auth
  title: ''
  type: Security
  url: https://www.medallia.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medallia.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.medallia.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.medallia.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.medallia.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.medallia.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.medallia.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medallia
- group: auth
  href: https://artifacts.apis.io/medallia/security/medallia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/medallia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/medallia/security/medallia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medallia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/medallia/security/medallia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medallia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medallia.com
created: '2026-12-15'
description: Medallia provides a comprehensive experience management platform that helps organizations capture, analyze, and act on customer, employee, product, and brand feedback across multiple channels. Their solutions include real‑time analytics, AI‑driven insights, and tools for improving satisfaction, loyalty, and business outcomes. Medallia serves enterprises in various industries such as retail, financial services, healthcare, and automotive, offering a cloud‑based suite to orchestrate experiences and drive growth.
image: https://www.medallia.com/wp-content/themes/medallia2024-new/assets/static/img/medallia-og-default-new.png
layout: provider
modified: '2026-12-15'
name: Medallia
nav: Providers
network: true
overview: 'Medallia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Experience Management, Customer Feedback, AI Insights, and Enterprise Software.


  Medallia''s developer surface includes support, pricing, engineering blog, documentation, and 19 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 22.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Medallia Domain Security
  slug: medallia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Medallia Vulnerability Disclosure
  slug: medallia-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Medallia Trust Center
  slug: medallia-trust-center
  summary_line: ISO 27001, ISO 27017, ISO 27018
slug: medallia
tags:
- Company
- Experience Management
- Customer Feedback
- AI Insights
- Enterprise Software
website: https://www.medallia.com
---

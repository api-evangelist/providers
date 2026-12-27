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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/flexdesk/hosts/flexdesk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexdesk-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexdesk/vendors/flexdesk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexdesk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flexdesk.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.flexdesk.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flexdesk.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.flexdesk.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flexdesk
- group: auth
  href: https://artifacts.apis.io/flexdesk/security/flexdesk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flexdesk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flexdesk/security/flexdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexdesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flexdesk.com/
created: '2026-12-16'
description: FlexDesk provides a portfolio management platform for corporate occupiers, centralizing lease data, collecting utilization and attendance insights, tracking office-related invoices, and managing on‑demand coworking programs. The solution helps real‑estate teams streamline operations, improve space utilization, and gain actionable analytics across their office and coworking assets, supporting flexible work strategies and cost optimization.
image: https://app.flexdesk.com/FlexDeskbanner.png
layout: provider
modified: '2026-12-16'
name: FlexDesk
nav: Providers
network: true
overview: 'FlexDesk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate Tech, Portfolio Management, Lease Analytics, and Co-Working.


  FlexDesk''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FlexDesk Domain Security
  slug: flexdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FlexDesk Vulnerability Disclosure
  slug: flexdesk-vulnerability-disclosure
  summary_line: no policy recorded
slug: flexdesk
tags:
- Company
- Real Estate Tech
- Portfolio Management
- Lease Analytics
- Co-Working
website: https://www.flexdesk.com/
---

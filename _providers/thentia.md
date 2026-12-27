---
access_model:
  confidence: low
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/thentia/lifecycle/thentia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thentia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thentia/conformance/thentia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thentia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thentia/well-known/thentia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thentia-well-known.yml
- group: other
  href: https://artifacts.apis.io/thentia/hosts/thentia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thentia-hosts.yml
- group: build
  href: https://artifacts.apis.io/thentia/integrations/thentia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/thentia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thentia/vendors/thentia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thentia-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://thentia.com/category/news/
- group: auth
  href: https://artifacts.apis.io/thentia/security/thentia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thentia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thentia.com/
- group: company
  title: ''
  type: Blog
  url: https://thentia.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://thentia.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.thentia.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://thentiacloud.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://thentia.com/security-overview/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thentia.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thentia.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://thentia.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/thentiacloud
- group: other
  title: ''
  type: X
  url: https://x.com/ThentiaCorp
- group: other
  title: ''
  type: Venue
  url: https://equityzen.com/company/thentia
created: '2026-12-23'
description: Thentia (Thentia Corporation) builds Thentia Cloud, a highly configurable, low-code government technology (GovTech) platform built for regulators, by regulators. It supports professional and occupational licensing bodies with license registration and renewals, complaints and investigations, inspections, public registers, board and committee management, quality assurance and continuing competence, finance and payments, document management and analytics, and states it can integrate with API-supported third-party web applications. Originally surfaced via the API Evangelist harvest backlog (secondary-market listing).
image: https://thentia.com/wp-content/uploads/2021/11/Thentia-Cloud-for-Regulators.jpg
layout: provider
modified: '2026-12-23'
name: Thentia
nav: Providers
network: true
overview: 'Thentia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Regulations, Licensing, and Compliance.


  Thentia''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Thentia Plans Pricing
  plan_count: 0
  slug: thentia-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Thentia Rate Limits
  slug: thentia-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 12.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Thentia Authentication
  slug: thentia-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Thentia Domain Security
  slug: thentia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thentia
tags:
- Company
- GovTech
- Regulations
- Licensing
- Compliance
- Public Sector
- Software-as-a-Service
- Low-Code
website: https://thentia.com/
---

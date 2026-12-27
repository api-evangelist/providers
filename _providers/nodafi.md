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
- description: GraphQL API for Nodafi providing query capabilities.
  name: Nodafi GraphQL API
  slug: nodafi-graphql-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.nodafi.com/security/
- group: design
  href: https://artifacts.apis.io/nodafi/conformance/nodafi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nodafi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nodafi/llms/nodafi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodafi-llms.txt
- group: other
  href: https://artifacts.apis.io/nodafi/hosts/nodafi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nodafi-hosts.yml
- group: other
  href: https://artifacts.apis.io/nodafi/vendors/nodafi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nodafi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nodafi.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.nodafi.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nodafi.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nodafi.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nodafi.com/guides/rm-budget/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nodafi.com/tools/vendor-onboarding-checklist/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nodaFi
- group: auth
  href: https://artifacts.apis.io/nodafi/security/nodafi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nodafi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nodafi/security/nodafi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nodafi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nodafi/security/nodafi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodafi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nodafi.com
created: '2026-12-17'
description: nodaFi provides a cloud‑based operations platform that manages work orders, site audits, preventive maintenance, vendor compliance, and capital planning for multi‑site property owners. The software is used by operators of self‑storage facilities, corporate offices, biotech labs, hotels, stadiums, schools, banks, community service sites, and retail/restaurant locations. It integrates QR‑based incident reporting, asset tracking, and budgeting tools to streamline daily facility management across thousands of sites.
image: https://www.nodafi.com/og-card.png
layout: provider
modified: '2026-12-17'
name: Nodafi
nav: Providers
network: true
overview: 'Nodafi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Facility Management, Work Order Software, Site Audits, Preventive Maintenance, and Vendor Compliance.


  Nodafi''s developer surface includes pricing, documentation, getting-started guide, and 13 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 23.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nodafi Domain Security
  slug: nodafi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nodafi Vulnerability Disclosure
  slug: nodafi-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nodafi Trust Center
  slug: nodafi-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: nodafi
tags:
- Facility Management
- Work Order Software
- Site Audits
- Preventive Maintenance
- Vendor Compliance
- Capital Planning
- Multi‑Site Operations
website: https://www.nodafi.com
---

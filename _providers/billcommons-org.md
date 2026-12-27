---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, read‑only REST API for Bill Commons providing legislative search and data across all 50 US states + DC.
  name: Bill Commons API
  slug: bill-commons-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/billcommons-org/plans/billcommons-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/billcommons-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/billcommons-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/billcommons-org/changelog/billcommons-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/billcommons-org-changelog.yml
- group: auth
  href: https://artifacts.apis.io/billcommons-org/authentication/billcommons-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/billcommons-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/billcommons-org/conformance/billcommons-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billcommons-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/billcommons-org/llms/billcommons-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billcommons-org-llms.txt
- group: other
  href: https://artifacts.apis.io/billcommons-org/hosts/billcommons-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billcommons-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/billcommons-org/vendors/billcommons-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/billcommons-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://billcommons.org/terms
- group: operate
  title: ''
  type: Support
  url: https://billcommons.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://billcommons.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://billcommons.org/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://billcommons.org/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://billcommons.org/docs/chatgpt
- group: docs
  title: ''
  type: APIReference
  url: https://api.billcommons.org/docs
- group: auth
  href: https://artifacts.apis.io/billcommons-org/security/billcommons-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billcommons-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billcommons.org/
- group: commercial
  href: https://artifacts.apis.io/billcommons-org/terms/billcommons-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/billcommons-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/billcommons-org/privacy/billcommons-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billcommons-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/billcommons-org/eligibility/billcommons-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/billcommons-org-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/billcommons-org/data-license/billcommons-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/billcommons-org-data-license.yml
created: '2026-10-30'
description: 'billcommons-org is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-30'
name: billcommons-org
nav: Providers
network: true
overview: 'billcommons-org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legislative, State bills, Open Source, and Research Tools.


  billcommons-org''s developer surface includes changelog, authentication, support, pricing, getting-started guide, API reference, and 15 more developer resources.'
plans:
- name: billcommons-org Plans Pricing
  plan_count: 5
  slug: billcommons-org-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 33.0
    discoverability: 51.8
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/billcommons-org/billcommons-org-2026-11-03T121721.png
security:
- kind: authentication
  name: billcommons-org Authentication
  slug: billcommons-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: billcommons-org Domain Security
  slug: billcommons-org-domain-security
  summary_line: TLSv1.3
slug: billcommons-org
tags:
- Legislative
- State bills
- Open Source
- Research Tools
website: https://billcommons.org/
---

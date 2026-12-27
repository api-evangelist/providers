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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Arbohq provides APIs for data services, 1099 filing, financial planning, and embedded finance as described on their documentation site.
  name: Arbohq API
  slug: arbohq-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/arbohq/vendors/arbohq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arbohq-vendors.yml
- group: operate
  href: https://artifacts.apis.io/arbohq/changelog/arbohq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arbohq-changelog.yml
- group: agent
  href: https://artifacts.apis.io/arbohq/well-known/arbohq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arbohq-well-known.yml
- group: other
  href: https://artifacts.apis.io/arbohq/hosts/arbohq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arbohq-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.arbohq.com/
- group: start
  title: ''
  type: SignUp
  url: https://arbohq.com/sign-up
- group: operate
  title: ''
  type: ChangeLog
  url: https://arbohq.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arbohq
- group: auth
  href: https://artifacts.apis.io/arbohq/security/arbohq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arbohq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arbohq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://arbohq.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://arbohq.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://arbohq.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://arbohq.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arbohq.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arbohq.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/arbohq/terms/arbohq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arbohq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arbohq/privacy/arbohq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arbohq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arbohq/eligibility/arbohq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arbohq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arbohq/data-license/arbohq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arbohq-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://arbohq.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: Arbohq provides an IRS‑Integrated Finance Platform designed for regulated teams such as accounting firms, lending underwriters, and government agencies. The solution automates transcript workflows, ensures compliance, and offers a suite of APIs for data services, 1099 filing, financial planning, and embedded finance, enabling secure, end‑to‑end financial operations.
image: https://framerusercontent.com/assets/BKiRtf1mKDgK7PTiqQzDzdlZnoc.png
layout: provider
modified: '2026-10-16'
name: Arbohq
nav: Providers
network: true
overview: 'Arbohq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Regulated, Platform, and Integration.


  Arbohq''s developer surface includes changelog, support, signup flow, documentation, API reference, getting-started guide, engineering blog, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 22.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.53
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 22.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arbohq/arbohq-2026-11-03T121056.png
security:
- kind: domain-security
  name: Arbohq Domain Security
  slug: arbohq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arbohq
tags:
- Finance
- Regulated
- Platform
- Integration
website: https://arbohq.com/
---

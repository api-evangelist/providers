---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/ovationcxm/plans/ovationcxm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ovationcxm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ovationcxm/changelog/ovationcxm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ovationcxm-changelog.yml
- group: design
  href: https://artifacts.apis.io/ovationcxm/conformance/ovationcxm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ovationcxm-conformance.yml
- group: other
  href: https://artifacts.apis.io/ovationcxm/hosts/ovationcxm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ovationcxm-hosts.yml
- group: other
  href: https://artifacts.apis.io/ovationcxm/vendors/ovationcxm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ovationcxm-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ovationcxm.com/blog-post-categories/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ovationcxm.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ovationcxm.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.ovationcxm.com/resources/news
- group: start
  title: ''
  type: Login
  url: https://ovationcxm.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.ovationcxm.com/team/andy-smith
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ovationcxm.com/blog-post-categories/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.ovationcxm.com/blog/values
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ovationcxm.com/banking-onboarding-orchestration
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ovationcxm
- group: auth
  href: https://artifacts.apis.io/ovationcxm/security/ovationcxm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovationcxm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ovationcxm.com
- group: other
  title: ''
  type: Image
  url: https://cdn.prod.website-files.com/633ae5005ebe99233fbae7db/6340ab218c1d69127df3d797_featured-image-ovation-cxm.jpg
coverage:
  checked: '2026-12-18'
  detail: Provider's website offers human‑readable pricing and product pages but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://www.ovationcxm.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: OvationCXM provides an orchestration platform designed to streamline banking and payments operations. The solution enables financial institutions to coordinate complex workflows, integrate disparate systems, and automate transaction processing, improving efficiency and reducing operational risk. Through a unified interface, OvationCXM offers tools for monitoring, reporting, and compliance, helping banks modernize their payment infrastructures and deliver better services to customers.
image: https://cdn.prod.website-files.com/633ae5005ebe99233fbae7db/6340ab218c1d69127df3d797_featured-image-ovation-cxm.jpg
layout: provider
modified: '2026-12-18'
name: OvationCXM
nav: Providers
network: true
overview: 'OvationCXM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Payments, and Orchestration.


  OvationCXM''s developer surface includes changelog, support, pricing, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: OvationCXM Plans Pricing
  plan_count: 4
  slug: ovationcxm-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 20.4
      score: 9.5
      weight: 0.15
    base: 21.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 42.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OvationCXM Domain Security
  slug: ovationcxm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ovationcxm
tags:
- Company
- Banking
- Payments
- Orchestration
website: https://ovationcxm.com
---

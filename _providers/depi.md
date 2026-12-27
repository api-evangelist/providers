---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: documented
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/depi/plans/depi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/depi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/depi/changelog/depi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/depi-changelog.yml
- group: auth
  href: https://artifacts.apis.io/depi/security/depi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/depi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/depi/conformance/depi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/depi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/depi/well-known/depi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/depi-security.txt
- group: agent
  href: https://artifacts.apis.io/depi/well-known/depi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/depi-well-known.yml
- group: other
  href: https://artifacts.apis.io/depi/hosts/depi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/depi-hosts.yml
- group: build
  href: https://artifacts.apis.io/depi/integrations/depi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/depi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/depi/vendors/depi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/depi-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://depi.security
- group: company
  title: ''
  type: Blog
  url: https://depi.security/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://depi.security/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lupin-Holmes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://depi.security/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://depi.security/terms
- group: start
  title: ''
  type: Login
  url: https://depi.landh.tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/depi-security
- group: other
  title: ''
  type: X
  url: https://x.com/depi_
- group: auth
  href: https://artifacts.apis.io/depi/security/depi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/depi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/depi/security/depi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/depi-domain-security.yml
created: '2026-12-15'
description: Depi (Depi Security, built by Lupin & Holmes) is an upstream software supply-chain security platform. It finds the vulnerabilities worth fixing across an organization's dependencies, packages and CI/CD pipelines, maps the upstream dependency graph end to end, and identifies the open-source maintainers behind them. The platform includes upstream threat intelligence, a Fix Inbox of candidate patches ready to ship, and incident-response blast-radius analysis. Depi is backed by Seedcamp.
image: https://depi.security/_astro/default.B_lMyneE_2wcCS8.jpg
layout: provider
modified: '2026-12-15'
name: Depi
nav: Providers
network: true
overview: 'Depi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Software Supply Chain, Dependency Management, and Vulnerability Management.


  Depi''s developer surface includes changelog, engineering blog, and 18 more developer resources.'
plans:
- name: Depi Plans Pricing
  plan_count: 3
  slug: depi-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Depi Rate Limits
  slug: depi-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 20.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.5
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Depi Domain Security
  slug: depi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Depi Vulnerability Disclosure
  slug: depi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: depi
tags:
- Company
- Security
- Software Supply Chain
- Dependency Management
- Vulnerability Management
- CI/CD
- Open Source
- Threat Intelligence
website: https://depi.security
---

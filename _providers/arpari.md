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
- group: agent
  href: https://artifacts.apis.io/arpari/well-known/arpari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arpari-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/arpari/plans/arpari-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arpari-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.arpari.com/
- group: design
  href: https://artifacts.apis.io/arpari/conformance/arpari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arpari-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arpari/llms/arpari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arpari-llms.txt
- group: other
  href: https://artifacts.apis.io/arpari/hosts/arpari-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arpari-hosts.yml
- group: build
  href: https://artifacts.apis.io/arpari/integrations/arpari-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arpari-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arpari/vendors/arpari-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arpari-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Arpari
- group: auth
  href: https://artifacts.apis.io/arpari/security/arpari-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arpari-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arpari/security/arpari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arpari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arpari.com
- group: company
  title: ''
  type: Blog
  url: https://www.arpari.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arpari.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://www.arpari.com/security
- group: operate
  title: ''
  type: Support
  url: https://www.arpari.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.arpari.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arpari.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arpari.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arpari/
created: '2026-12-09'
description: Arpari is a Y Combinator-backed treasury management platform built for complex account structures, letting finance teams securely manage treasury operations from a single platform. It provides multi-bank visibility and aggregated reporting, transaction tagging, balance and transaction alerts, cash forecasting and budget reporting, multi-entity hierarchies and ownership structures, multi-bank and bulk payment execution with approval workflows and positive pay, role-based and segmented access controls, and bank, ERP/accounting and invoice AP/AR syncs. It serves CFOs, controllers, treasury managers and FP&A teams in real estate/REITs, holding companies, SaaS, manufacturing and professional services. No public developer API or documentation is published on arpari.com.
image: https://cdn.prod.website-files.com/65add6a49a9426589c2bfb6b/6a4f67ba7330468b95149530_Header.png
layout: provider
modified: '2026-12-09'
name: Arpari
nav: Providers
network: true
overview: 'Arpari is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Treasury Management, Cash Management, Fintech, and Payments.


  Arpari''s developer surface includes engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: Arpari Plans Pricing
  plan_count: 5
  slug: arpari-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Arpari Rate Limits
  slug: arpari-rate-limits
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 20.4
      score: 20.3
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Arpari Domain Security
  slug: arpari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Arpari Trust Center
  slug: arpari-trust-center
  summary_line: SOC 2
slug: arpari
tags:
- Company
- Treasury Management
- Cash Management
- Fintech
- Payments
- Banking
- Cash Forecasting
- Finance
website: https://www.arpari.com
---

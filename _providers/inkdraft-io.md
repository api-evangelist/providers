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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: InkDraft provides a SaaS platform for proposal, contract and NDA generation with AI assistance.
  name: InkDraft API
  slug: inkdraft-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/inkdraft-io/plans/inkdraft-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inkdraft-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inkdraft-io/changelog/inkdraft-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inkdraft-io-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://inkdraft.io/security
- group: design
  href: https://artifacts.apis.io/inkdraft-io/conformance/inkdraft-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inkdraft-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inkdraft-io/llms/inkdraft-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inkdraft-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/inkdraft-io/well-known/inkdraft-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inkdraft-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/inkdraft-io/hosts/inkdraft-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inkdraft-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/inkdraft-io/vendors/inkdraft-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inkdraft-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://inkdraft.io/security
- group: start
  title: ''
  type: Login
  url: https://inkdraft.io/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://inkdraft.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://inkdraft.io/blog/client-onboarding-after-signing
- group: auth
  href: https://artifacts.apis.io/inkdraft-io/security/inkdraft-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inkdraft-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inkdraft-io/security/inkdraft-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkdraft-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inkdraft.io/
- group: docs
  title: ''
  type: Documentation
  url: https://inkdraft.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://inkdraft.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://inkdraft.io/blog
- group: company
  title: ''
  type: About
  url: https://inkdraft.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inkdraft.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inkdraft.io/legal/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://inkdraft.io/api/mcp
  - status: 200
    url: https://inkdraft.io/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: InkDraft is a SaaS platform that transforms post‑call sales conversations into structured proposals, contracts, and NDAs, enabling service businesses to capture deal terms, obtain electronic signatures, and collect payments—all within a secure, AI‑assisted workflow. Built by Hiestand Digital in Switzerland, InkDraft offers templates, AI‑generated drafts, and integrations while ensuring data privacy and compliance.
image: https://inkdraft.io/opengraph-image
layout: provider
modified: '2026-11-12'
name: InkDraft
nav: Providers
network: true
overview: 'InkDraft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Sales, Artificial Intelligence, Contracts, and Proposals.


  InkDraft''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: InkDraft Plans Pricing
  plan_count: 4
  slug: inkdraft-io-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 31.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inkdraft-io/inkdraft-io-2026-12-08T220553.png
security:
- kind: domain-security
  name: InkDraft Domain Security
  slug: inkdraft-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: InkDraft Trust Center
  slug: inkdraft-io-trust-center
  summary_line: PCI DSS, GDPR
slug: inkdraft-io
tags:
- Software-as-a-Service
- Sales
- Artificial Intelligence
- Contracts
- Proposals
- Service Business
website: https://inkdraft.io/
---

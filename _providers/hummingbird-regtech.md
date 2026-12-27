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
- description: Login-gated REST API for the Hummingbird financial-crime compliance platform — used to create and manage investigations, cases, customer profiles, and regulatory-reporting workflow data programmatical
  name: Hummingbird API
  slug: hummingbird-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/hummingbird-regtech/security/hummingbird-regtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hummingbird-regtech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hummingbird.co/
- group: start
  title: ''
  type: Portal
  url: https://api.hummingbird.co/
- group: docs
  title: ''
  type: Documentation
  url: https://api.hummingbird.co/
- group: operate
  title: ''
  type: Support
  url: https://info.hummingbird.co/support
- group: company
  title: ''
  type: Blog
  url: https://www.hummingbird.co/resources
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hummingbird.co/resources?category=Product
- group: start
  title: ''
  type: Login
  url: https://app.hummingbird.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hummingbird.co/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.hummingbird.co/apps
- group: auth
  href: https://artifacts.apis.io/hummingbird-regtech/security/hummingbird-regtech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hummingbird-regtech-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hummingbird.co/
- group: auth
  href: https://artifacts.apis.io/hummingbird-regtech/security/hummingbird-regtech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hummingbird-regtech-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hummingbird.co/security
- group: agent
  href: https://artifacts.apis.io/hummingbird-regtech/llms/hummingbird-regtech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hummingbird-regtech-llms.txt
- group: other
  href: https://artifacts.apis.io/hummingbird-regtech/privacy/hummingbird-regtech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hummingbird-regtech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hummingbird-regtech/compliance/hummingbird-regtech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hummingbird-regtech-compliance.yml
created: '2026-07-17'
description: Hummingbird RegTech, Inc. is a financial-crime compliance (RegTech) platform that unifies risk and compliance operations for banks, fintechs, and financial institutions. The product spans customer screening (sanctions, PEP, and adverse-media), transaction monitoring, case management and investigations, and automated regulatory reporting (SAR/STR/CTR filing), layered with AI agents and no-code automations plus 60+ pre-built app integrations to data warehouses, CRMs, and third-party screening providers. Hummingbird exposes a login-gated Hummingbird API for programmatically creating and managing investigations, cases, and compliance workflow data. This profile was surfaced as a portfolio company of Battery Ventures and enriched from Hummingbird's public web surface by the API Evangelist pipeline.
image: https://www.hummingbird.co/
layout: provider
modified: '2026-07-19'
name: Hummingbird RegTech
nav: Providers
network: true
overview: 'Hummingbird RegTech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, RegTech, Compliance, AML, and Financial Crime.


  Hummingbird RegTech''s developer surface includes developer portal, documentation, support, engineering blog, changelog, and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hummingbird-regtech/hummingbird-regtech-2026-07-25T221723.png
security:
- kind: domain-security
  name: Hummingbird RegTech Domain Security
  slug: hummingbird-regtech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hummingbird RegTech Vulnerability Disclosure
  slug: hummingbird-regtech-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Hummingbird RegTech Trust Center
  slug: hummingbird-regtech-trust-center
  summary_line: SOC 2 (Security, Availability, and Confidentiality)
slug: hummingbird-regtech
tags:
- Company
- RegTech
- Compliance
- AML
- Financial Crime
- Case Management
- Transaction Monitoring
- Regulatory Reporting
- KYC
- Investigations
website: https://www.hummingbird.co/
---

---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API providing real-time fraud risk scores including Synthetic Abuse Score, ID Theft Score, First-Party Fraud Score, and PII Risk Scores. Returns a numeric score (0–999) along with reason codes ex
  name: SentiLink Fraud Scores API
  slug: sentilink-fraud-scores-api
- description: REST API providing programmatic access to the U.S. Treasury Check Verification Service (TCVS), enabling real-time, high-volume Treasury check validation for financial institutions. Accepts check symbo
  name: SentiLink TCVS API
  slug: sentilink-tcvs-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/sentilink/security/sentilink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sentilink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sentilink/security/sentilink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentilink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sentilink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sentilink.com/product-overview
- group: company
  title: ''
  type: Blog
  url: https://resources.sentilink.com/blog
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sentilink
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sentilink/
- group: other
  title: ''
  type: X
  url: https://x.com/sentilink
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentilink.com/product-overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sentilink.com/
- group: start
  title: ''
  type: Sandbox
  url: https://api.sandbox-sentilink.com
- group: commercial
  href: https://artifacts.apis.io/sentilink/plans/sentilink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentilink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sentilink/rate-limits/sentilink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sentilink-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sentilink/finops/sentilink-finops.yml
  title: ''
  type: FinOps
  url: finops/sentilink-finops.yml
- group: other
  href: https://artifacts.apis.io/sentilink/compliance/sentilink-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sentilink-compliance.yml
created: '2026-06-13'
description: SentiLink is an identity fraud prevention platform that empowers financial institutions to transact confidently by stopping synthetic identity fraud, account takeover, and first-party fraud at the point of account application and beyond. The platform provides a REST API delivering real-time scores and signals derived from behavioral and identity data, enabling lenders, banks, credit unions, and fintechs to make instant, accurate decisions without adding friction to the onboarding experience.
finops:
- has_sources: false
  method: generated
  name: SentiLink Finops
  primary_unit: ''
  service_category: ''
  slug: sentilink-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sentilink.png
jsonld:
- class_count: 8
  name: Sentilink Context
  property_count: 18
  slug: sentilink-context
layout: provider
modified: '2026-06-13'
name: SentiLink
nav: Providers
network: true
overview: 'SentiLink is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fraud Prevention, Identity Verification, Synthetic Identity, Account Takeover, and First-Party Fraud.


  The SentiLink catalog on APIs.io includes 1 JSON-LD context.


  SentiLink''s developer surface includes documentation, engineering blog, pricing, sandbox, and 11 more developer resources.'
plans:
- name: SentiLink Plans Pricing
  plan_count: 2
  slug: sentilink-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: SentiLink Rate Limits
  slug: sentilink-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 20.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sentilink/sentilink-2026-06-20T193706.png
security:
- kind: domain-security
  name: SentiLink Domain Security
  slug: sentilink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SentiLink Trust Center
  slug: sentilink-trust-center
  summary_line: SOC 2
slug: sentilink
tags:
- Fraud Prevention
- Identity Verification
- Synthetic Identity
- Account Takeover
- First-Party Fraud
- Financial Services
- Risk Scoring
- Fintech
- KYC
- AML
website: https://www.sentilink.com/
---

---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
- group: operate
  href: https://artifacts.apis.io/palette/rate-limits/palette-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/palette-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://palettehq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.palettehq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://palettehq.com/plans
- group: company
  title: ''
  type: Blog
  url: https://palettehq.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.palettehq.com/#/login
- group: operate
  title: ''
  type: Support
  url: https://palettehq.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://palettehq.com/terms-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://palette.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://palettehq.com/security
- group: auth
  href: https://artifacts.apis.io/palette/security/palette-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/palette-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/palette/security/palette-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palette-domain-security.yml
- group: design
  href: https://artifacts.apis.io/palette/conformance/palette-conformance.yml
  title: ''
  type: Conformance
  url: conformance/palette-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://palettehq.com/security
- group: agent
  href: https://artifacts.apis.io/palette/llms/palette-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palette-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PaletteHQ
- group: design
  href: https://artifacts.apis.io/palette/lifecycle/palette-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/palette-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/palette/plans/palette-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/palette-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/palette/terms/palette-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/palette-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/palette/compliance/palette-compliance.yml
  title: ''
  type: Attestations
  url: compliance/palette-compliance.yml
- group: other
  href: https://artifacts.apis.io/palette/eligibility/palette-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/palette-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/palette/data-license/palette-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/palette-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Palette's only documentation host, doc.palettehq.com, historically 302'd to https://app.palettehq.com/#/login — the reference required an active tenant — and it now returns CloudFront 502 "Failed to contact the origin" on every path, while the API host api.palettehq.com is a dangling CNAME to an NXDOMAIN Elastic Beanstalk environment, so the API that Palette monitors as a component on its own status page has no reachable reference at all.
  evidence:
  - status: 502
    url: https://doc.palettehq.com/
  - status: 404
    url: https://palettehq.com/openapi.json
  - status: 404
    url: https://palettehq.com/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Palette (Palette HQ) is a sales commission and incentive compensation management platform that automates the calculation, tracking, and payout of sales commissions in real time. It lets revenue operations and finance teams design complex commission plans, run scenario analysis and forecasting, give reps live visibility into earnings through performance dashboards, and keep audit trails for compliance. Palette connects to CRMs (Salesforce, HubSpot, Pipedrive, Close, Outreach, Bullhorn, Sellsy), billing systems (Stripe, Chargebee, QuickBooks, Xero, NetSuite, Pennylane), and data warehouses (Snowflake, BigQuery, Redshift) via one-click integrations rather than a public developer API. The company is SOC 2 Type II compliant and backed by Bain Capital Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/palette.png
layout: provider
modified: '2026-08-13'
name: Palette
nav: Providers
network: true
overview: 'Palette is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Sales Compensation, Commission Management, and Revenue Operations.


  Palette''s developer surface includes documentation, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: Palette Plans Pricing
  plan_count: 3
  slug: palette-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Palette Rate Limits
  slug: palette-rate-limits
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 26.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 67.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 28.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/palette/palette-2026-08-07T191317.png
security:
- kind: domain-security
  name: Palette Domain Security
  slug: palette-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Palette Vulnerability Disclosure
  slug: palette-vulnerability-disclosure
  summary_line: no policy recorded
slug: palette
tags:
- Company
- Ai Apps
- Sales Compensation
- Commission Management
- Revenue Operations
- Sales
- FinOps
- Software-as-a-Service
website: https://palettehq.com/
---

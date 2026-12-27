---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
- group: company
  title: ''
  type: Website
  url: https://www.ciro.io/
- group: start
  title: ''
  type: Login
  url: https://app.ciro.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ciro.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ciro.io/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ciro.io
- group: auth
  href: https://artifacts.apis.io/ciro/security/ciro-trust-center.yml
  title: ''
  type: Compliance
  url: security/ciro-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ciro/lifecycle/ciro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ciro-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ciro/security/ciro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciro-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ciro/llms/ciro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ciro-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ciro/plans/ciro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ciro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ciro/rate-limits/ciro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ciro-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/ciro/packages/ciro-packages.yml
  title: ''
  type: Packages
  url: packages/ciro-packages.yml
- group: commercial
  href: https://artifacts.apis.io/ciro/terms/ciro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ciro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ciro/privacy/ciro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ciro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ciro/compliance/ciro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ciro-compliance.yml
- group: other
  href: https://artifacts.apis.io/ciro/eligibility/ciro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ciro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ciro/data-license/ciro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ciro-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Ciro ships its AI prospecting agent only as a Slack app and a hosted web application — api.ciro.io, docs.ciro.io, developer.ciro.io and developers.ciro.io are all NXDOMAIN, and the 15-URL sitemap contains no developer, docs or API page at all.
  evidence:
  - status: 404
    url: https://ciro.io/openapi.json
  - status: 404
    url: https://www.ciro.io/docs
  - status: 404
    url: https://app.ciro.io/mcp
  - status: 404
    url: https://app.ciro.io/graphql
  - status: 404
    url: https://ciro.io/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/ciro-io
  - status: 200
    url: https://www.ciro.io/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Ciro (Ciro Technologies Inc.) is an AI sales platform that finds a revenue team's best accounts, deeply qualifies each contact, runs a contact data waterfall for verified emails and phone numbers, and writes signal-based outbound that is pushed directly into existing sales tools. Reps command Ciro in plain English from Slack, where it runs prospect searches, enriches contacts, queries the CRM, analyzes CSVs, drafts multi-step personalized email sequences, and recommends the highest-ROI campaigns. It integrates with Salesforce and HubSpot (CRM); Salesloft, Outreach, Gong Engage, and Instantly (sales engagement); Slack; and webhook-based export to Clay and Zapier. Ciro is sold through a sales-led motion with no published pricing, is SOC 2 Type II certified, and was backed by Y Combinator and CRV. On 2026-07-08 Reevo announced it had acquired Ciro and is folding the prospecting agent into its revenue operating system; ciro.io remains live and still sells, and every page now carries
  an "acquired by Reevo" banner. Ciro was surfaced as a portfolio company of CRV and enriched into the API Evangelist network. It publishes no public developer API, no developer documentation, no OpenAPI, GraphQL, MCP or AsyncAPI contract, no SDK in any package registry, and no /.well-known/ document — every one of those was probed on 2026-08-14 and missed.
image: https://ciro.io/og-image.png
layout: provider
modified: '2026-08-14'
name: Ciro
nav: Providers
network: true
overview: Ciro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Sales Intelligence, Sales Engagement, and Prospecting.
plans:
- name: Ciro Plans Pricing
  plan_count: 0
  slug: ciro-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Ciro Rate Limits
  slug: ciro-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.68
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ciro/ciro-2026-07-25T205418.png
security:
- kind: domain-security
  name: Ciro Domain Security
  slug: ciro-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Ciro Trust Center
  slug: ciro-trust-center
  summary_line: SOC 2 Type II
slug: ciro
tags:
- Company
- Sales
- Sales Intelligence
- Sales Engagement
- Prospecting
- Contact Enrichment
- Lead Generation
- Go-To-Market
- Artificial Intelligence
- CRM
- Slack
- B2B
- Data Enrichment
website: https://www.ciro.io/
---

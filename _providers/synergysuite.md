---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/synergysuite/plans/synergysuite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synergysuite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synergysuite/rate-limits/synergysuite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synergysuite-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.synergysuite.com/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.synergysuite.com/feed/
- group: auth
  href: https://artifacts.apis.io/synergysuite/security/synergysuite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synergysuite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synergysuite.com/
- group: operate
  title: ''
  type: Support
  url: https://support.synergysuite.com/
- group: company
  title: ''
  type: Blog
  url: https://www.synergysuite.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.synergysuite.com/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synergysuite.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synergysuite.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.synergysuite.com/gdpr-data-protection/
- group: design
  href: https://artifacts.apis.io/synergysuite/lifecycle/synergysuite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synergysuite-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.synergysuite.com/
- group: design
  href: https://artifacts.apis.io/synergysuite/conformance/synergysuite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synergysuite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synergysuite/llms/synergysuite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synergysuite-llms.txt
- group: commercial
  href: https://artifacts.apis.io/synergysuite/terms/synergysuite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synergysuite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synergysuite/privacy/synergysuite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synergysuite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synergysuite/compliance/synergysuite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/synergysuite-compliance.yml
- group: other
  href: https://artifacts.apis.io/synergysuite/eligibility/synergysuite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synergysuite-eligibility.yml
coverage:
  checked: '2026-08-29'
  detail: SynergySuite runs a production integration surface — POS Integrations, EDI and Data Services are separately monitored components on its own status page — but distributes the API contract through partners.synergysuite.com, which 302s every unauthenticated request to a Freshdesk login at /support/login, and no api., docs. or developer. subdomain exists for synergysuite.com in DNS or in Certificate Transparency.
  evidence:
  - status: 302
    url: https://partners.synergysuite.com/
  - status: 302
    url: https://partners.synergysuite.com/support/login
  - status: 200
    url: https://status.synergysuite.com/api/v2/summary.json
  - status: 403
    url: https://www.synergysuite.com/openapi.json
  - status: 404
    url: https://partners.synergysuite.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-08-29'
description: 'SynergySuite is a back-of-house restaurant management platform for multi-unit and enterprise restaurant operators, founded in 2011 and operating across the United States, United Kingdom and Ireland. The suite covers inventory and purchasing, recipe and food costing, food safety and HACCP checklists, labor scheduling, cash management, human resources and business intelligence, delivered through a web interface and mobile applications. Its operational value depends on integration: SynergySuite ingests sales and order data from point-of-sale platforms including Toast, PAR Brink, NCR Aloha, Appetize by SpotOn and Oracle MICROS Simphony, and exchanges data with accounting, payroll, supplier and HR systems over POS integrations, EDI and data services. That integration surface is operated as a first-class product — it is monitored as named components on the company status page — but the API contract and reference are distributed through a partner portal that requires a login rather
  than a public developer site.'
layout: provider
modified: '2026-10-06'
name: SynergySuite
nav: Providers
network: true
overview: 'SynergySuite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, Restaurant Management, and Back Of House.


  SynergySuite''s developer surface includes engineering blog, support, pricing, and 17 more developer resources.'
plans:
- name: SynergySuite Plans Pricing
  plan_count: 0
  slug: synergysuite-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: SynergySuite Rate Limits
  slug: synergysuite-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 18.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 14.3
  previous_composite: 19.4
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
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synergysuite/synergysuite-2026-09-02T161500.png
security:
- kind: domain-security
  name: SynergySuite Domain Security
  slug: synergysuite-domain-security
  summary_line: TLSv1.3 · DMARC
slug: synergysuite
tags:
- Company
- Restaurant
- Hospitality
- Restaurant Management
- Back Of House
- Inventory
- Food Safety
- Workforce Scheduling
- Point Of Sale Integration
- Business Intelligence
- EDI
- Software-as-a-Service
website: https://www.synergysuite.com/
---

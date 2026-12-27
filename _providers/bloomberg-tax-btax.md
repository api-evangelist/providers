---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/bloomberg-tax-btax/well-known/bloomberg-tax-btax-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-tax-btax-www-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-tax-btax/well-known/bloomberg-tax-btax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-tax-btax-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tax-btax/hosts/bloomberg-tax-btax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-tax-btax-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tax-btax/vendors/bloomberg-tax-btax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-tax-btax-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tax-btax/plans/bloomberg-tax-btax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-tax-btax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-tax-btax/rate-limits/bloomberg-tax-btax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-tax-btax-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tax-btax/finops/bloomberg-tax-btax-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-tax-btax-finops.yml
- group: company
  title: ''
  type: Website
  url: https://pro.bloombergtax.com/
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-tax-btax/security/bloomberg-tax-btax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-tax-btax-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bloomberg-tax
- group: start
  title: ''
  type: Portal
  url: https://pro.bloombergtax.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloombergindustry.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://professional.bloomberg.com/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tax-btax/terms/bloomberg-tax-btax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-tax-btax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tax-btax/eligibility/bloomberg-tax-btax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-tax-btax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-tax-btax/ai-preferences/bloomberg-tax-btax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-tax-btax-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tax-btax/data-license/bloomberg-tax-btax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-tax-btax-data-license.yml
- group: company
  title: ''
  type: Blog
  url: https://pro.bloombergtax.com/insights/
- group: operate
  title: ''
  type: Contact
  url: https://pro.bloombergtax.com/request-demo/
coverage:
  checked: '2026-11-25'
  detail: Bloomberg Tax is sold as a subscription research web product at pro.bloombergtax.com; the previously recorded API host api.bloombergtax.com does not resolve in DNS and no developer docs, contract, llms.txt or MCP surface are published.
  evidence:
  - status: 0
    url: https://api.bloombergtax.com/
  - status: 200
    url: https://pro.bloombergtax.com/
  - status: 404
    url: https://pro.bloombergtax.com/llms.txt
  - status: 404
    url: https://pro.bloombergtax.com/transfer-pricing/
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Bloomberg Tax (BTAX) is a comprehensive tax research, planning, and compliance platform providing tax professionals with authoritative primary sources, expert analysis, and practical tools. Bloomberg Tax covers federal, state, and international tax law and is sold as a subscription web product; it publishes no public developer API.
features:
- description: Access to IRC, regulations, rulings, and court decisions.
  name: Primary Tax Sources
- description: Bloomberg Tax practitioner analysis and practice portfolios.
  name: Expert Analysis
- description: Federal, state, local, and international tax rates data.
  name: Tax Rates Database
- description: Real-time tax news and regulatory update alerts.
  name: News and Updates
- description: Comparables databases and documentation tools for transfer pricing.
  name: Transfer Pricing Tools
- description: Integration with tax workpaper and compliance software.
  name: Workpapers Integration
finops:
- has_sources: false
  method: generated
  name: Bloomberg Tax (BTAX) Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-tax-btax-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-tax-btax.png
layout: provider
modified: '2026-11-25'
name: Bloomberg Tax (BTAX)
nav: Providers
network: true
overview: 'Bloomberg Tax (BTAX) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tax, Tax Research, Tax Compliance, Tax Planning, and Federal Tax.


  Bloomberg Tax (BTAX)''s developer surface includes developer portal, support, engineering blog, and 18 more developer resources.'
plans:
- name: Bloomberg Tax (BTAX) Plans Pricing
  plan_count: 3
  slug: bloomberg-tax-btax-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Bloomberg Tax (BTAX) Rate Limits
  slug: bloomberg-tax-btax-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 13.3
      score: 21.9
      weight: 0.15
    base: 18.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 16.7
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-tax-btax/bloomberg-tax-btax-2026-06-20T173507.png
security:
- kind: domain-security
  name: Bloomberg Tax (BTAX) Domain Security
  slug: bloomberg-tax-btax-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bloomberg-tax-btax
tags:
- Tax
- Tax Research
- Tax Compliance
- Tax Planning
- Federal Tax
- International Tax
- Bloomberg Tax
use_cases:
- description: Research federal and state tax law using authoritative primary sources.
  name: Tax Research
- description: Analyze tax planning strategies with expert guidance and analysis.
  name: Tax Planning
- description: Navigate international tax obligations and transfer pricing rules.
  name: International Tax Compliance
- description: Integrate Bloomberg Tax data into tax software and ERP systems.
  name: Tax Technology Integration
website: https://pro.bloombergtax.com/
---

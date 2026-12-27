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
    mcp_server: platform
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://lucemhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://lucemhealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://lucemhealth.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lucemhealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lucemhealth.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://lucemhealth.com/report-security-issue/
- group: auth
  href: https://artifacts.apis.io/lucem-health/security/lucem-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lucem-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lucem-health/security/lucem-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucem-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lucem-health/llms/lucem-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucem-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lucem-health/plans/lucem-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucem-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lucem-health/rate-limits/lucem-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lucem-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lucem-health/terms/lucem-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lucem-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lucem-health/privacy/lucem-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lucem-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lucem-health/eligibility/lucem-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lucem-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lucem-health/data-license/lucem-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lucem-health-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Lucem Health delivers its Reveal clinical-AI programs as a managed integration into a customer's EHR and PACS rather than as a product with an API — api., docs., developer., portal. and app.lucemhealth.com do not resolve in DNS, the 25-page WordPress sitemap contains no developer, docs or pricing URL, and the "For AI Innovators" page routes model partners to a partnership conversation instead of a self-service surface.
  evidence:
  - status: 200
    url: https://lucemhealth.com/page-sitemap.xml
  - status: 404
    url: https://lucemhealth.com/llms.txt
  - status: 404
    url: https://lucemhealth.com/.well-known/api-catalog
  - status: 200
    url: https://lucemhealth.com/for-ai-innovators/
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: Lucem Health is a clinical-AI company founded in 2021 with Mayo Clinic Platform, backed by Mayo Clinic, Commure and Rally Ventures. Its Lucem Health Reveal programs apply clinically validated AI models to a health system's existing data to surface patients at elevated risk of serious or chronic disease — arrhythmias, colorectal cancer, liver disease, lung cancer and Type 1 diabetes — and deliver those insights into existing clinical workflows without changing how clinicians practice. The company also runs a Clinical AI SolutionOps practice that helps AI innovators and life-sciences organizations deploy, scale and commercialize models against provider data. Integration is delivered as a managed service into EHR, PACS and other clinical systems; as of 2026-08-25 Lucem Health publishes no public developer portal, API reference or machine-readable contract.
image: https://lucemhealth.com/wp-content/uploads/2022/07/LucemHealth-Full-Logo-in-Color.svg
layout: provider
mcp_servers:
- description: Remote MCP server at lucemhealth.com over HTTP.
  name: Lucem Health MCP Server
  slug: lucem-health
modified: '2026-08-25'
name: Lucem Health
nav: Providers
network: true
overview: 'Lucem Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Machine Learning, and Clinical Decision Support.


  Lucem Health''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Lucem Health Plans Pricing
  plan_count: 0
  slug: lucem-health-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Lucem Health Rate Limits
  slug: lucem-health-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 12.1
      score: 16.6
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 9.5
  previous_composite: 14.4
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucem-health/lucem-health-2026-09-02T150326.png
security:
- kind: domain-security
  name: Lucem Health Domain Security
  slug: lucem-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lucem Health Vulnerability Disclosure
  slug: lucem-health-vulnerability-disclosure
  summary_line: Hackerone
slug: lucem-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Machine Learning
- Clinical Decision Support
- Early Disease Detection
- Population Health
- Life Sciences
- Electronic Health Records
website: https://lucemhealth.com/
---

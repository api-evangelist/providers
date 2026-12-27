---
access_model:
  confidence: medium
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: Bardeen is an AI-powered automation platform for automating repetitive tasks across web applications.
  name: Bardeen
  slug: bardeen
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/bardeen/finops/bardeen-finops.yml
  title: ''
  type: FinOps
  url: finops/bardeen-finops.yml
- group: auth
  href: https://artifacts.apis.io/bardeen/security/bardeen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bardeen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bardeen/security/bardeen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bardeen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bardeen/security/bardeen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bardeen-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bardeenai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bardeen
- group: company
  title: ''
  type: Website
  url: https://www.bardeen.ai
- group: build
  title: ''
  type: Integrations
  url: https://www.bardeen.ai/integrations
- group: commercial
  href: https://artifacts.apis.io/bardeen/plans/bardeen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bardeen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bardeen/rate-limits/bardeen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bardeen-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/bardeen/changelog/bardeen-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bardeen-changelog.yml
- group: design
  href: https://artifacts.apis.io/bardeen/lifecycle/bardeen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bardeen-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bardeen/conformance/bardeen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bardeen-conformance.yml
- group: build
  href: https://artifacts.apis.io/bardeen/packages/bardeen-packages.yml
  title: ''
  type: Packages
  url: packages/bardeen-packages.yml
- group: agent
  href: https://artifacts.apis.io/bardeen/llms/bardeen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bardeen-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.bardeen.ai/security
- group: auth
  title: ''
  type: Security
  url: https://www.bardeen.ai/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bardeen.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bardeen.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bardeen.ai/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.bardeen.ai/start
- group: operate
  title: ''
  type: Support
  url: https://www.bardeen.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.bardeen.ai/blog
- group: commercial
  href: https://artifacts.apis.io/bardeen/terms/bardeen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bardeen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bardeen/privacy/bardeen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bardeen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bardeen/compliance/bardeen-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bardeen-compliance.yml
- group: other
  href: https://artifacts.apis.io/bardeen/eligibility/bardeen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bardeen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bardeen/ai-preferences/bardeen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bardeen-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bardeen/data-license/bardeen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bardeen-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: 'Bardeen ships a browser-extension automation product and no API: docs.bardeen.ai is NXDOMAIN, https://www.bardeen.ai/developer-program (which once advertised early SDK access) 301s to the homepage, and none of the 3,155 URLs in the sitemap is an API, SDK, webhook or developer page.'
  evidence:
  - status: 0
    url: https://docs.bardeen.ai
  - status: 301
    url: https://www.bardeen.ai/developer-program
  - status: 404
    url: https://www.bardeen.ai/openapi.json
  - status: 404
    url: https://www.bardeen.ai/.well-known/agent-card.json
  - status: 404
    url: https://www.getwiq.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-03-27'
description: Bardeen is an AI automation platform from Bardeen Inc (San Francisco, CA) that automates repetitive go-to-market work — web scraping, web search, contact and company enrichment, and AI-assisted data tasks — from a browser extension that runs against the sites and SaaS tools a user is already signed in to. Work is metered in credits rather than API calls, and automations can run locally in the browser or in Bardeen's cloud. The company also ships WIQ (getwiq.ai), a Workflow Intelligence Platform that reconstructs how work actually happens from browser and system-of-record data. Bardeen consumes other people's APIs through native connectors and generic HTTP actions; it publishes no public API of its own.
finops:
- has_sources: false
  method: generated
  name: Bardeen Finops
  primary_unit: request
  service_category: API
  slug: bardeen-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bardeen.png
layout: provider
modified: '2026-08-29'
name: Bardeen
nav: Providers
network: true
overview: 'Bardeen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Automation, Workflow Automation, Web Scraping, Data Enrichment, and Browser Extension.


  Bardeen''s developer surface includes changelog, pricing, signup flow, support, engineering blog, and 24 more developer resources.'
plans:
- name: Bardeen Plans Pricing
  plan_count: 4
  slug: bardeen-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Bardeen Rate Limits
  slug: bardeen-rate-limits
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 32.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 35.0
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
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bardeen/bardeen-2026-06-20T172958.png
security:
- kind: domain-security
  name: Bardeen Domain Security
  slug: bardeen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bardeen Vulnerability Disclosure
  slug: bardeen-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Bardeen Trust Center
  slug: bardeen-trust-center
  summary_line: SOC 2 Type 2, GDPR, CASA Tier 2, CASA Tier 3, OWASP ASVS
slug: bardeen
tags:
- AI Automation
- Workflow Automation
- Web Scraping
- Data Enrichment
- Browser Extension
- Sales Automation
- No-Code
- Go-To-Market
website: https://www.bardeen.ai
---

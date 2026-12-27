---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.lavender.ai
- group: company
  title: ''
  type: Blog
  url: https://www.lavender.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.lavender.ai/blog?category=Product+Help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lavender.ai/coach#pricing
- group: start
  title: ''
  type: SignUp
  url: https://install.lavender.ai
- group: start
  title: ''
  type: Login
  url: https://dashboard.lavender.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lavender.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lavender.ai/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.lavender.ai/privacy
- group: design
  href: https://artifacts.apis.io/lavender/conformance/lavender-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lavender-conformance.yml
- group: build
  href: https://artifacts.apis.io/lavender/packages/lavender-packages.yml
  title: ''
  type: Packages
  url: packages/lavender-packages.yml
- group: commercial
  href: https://artifacts.apis.io/lavender/plans/lavender-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lavender-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lavender/security/lavender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lavender-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lavender/llms/lavender-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lavender-llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/lavenderhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/itslavenderduh/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@itslavenderduh/videos
- group: commercial
  href: https://artifacts.apis.io/lavender/terms/lavender-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lavender-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lavender/privacy/lavender-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lavender-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lavender/compliance/lavender-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lavender-compliance.yml
- group: other
  href: https://artifacts.apis.io/lavender/eligibility/lavender-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lavender-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lavender/ai-preferences/lavender-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lavender-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lavender/data-license/lavender-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lavender-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Lavender ships only end-user software — a Chrome/Outlook extension, a dashboard and a Salesforce integration — and exposes no developer surface at all: contract discovery across www, api, app, dashboard and docs subdomains found no OpenAPI, GraphQL, MCP or agent card, and docs.lavender.ai is a dangling Stoplight host (CNAME ingress.stoplight.io) that Cloudflare answers with error 1014.'
  evidence:
  - status: 404
    url: https://api.lavender.ai/openapi.json
  - status: 404
    url: https://www.lavender.ai/.well-known/agent-card.json
  - status: 403
    url: https://docs.lavender.ai/openapi.json
  - note: Soft 200 — SPA catch-all returning text/html for every path, not a spec. Recorded so a later round does not read it as a contract.
    status: 200
    url: https://app.lavender.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Lavender is an AI email intelligence company for sales teams. Its Email Coach is a browser extension and Outlook add-in that scores and coaches outbound sales email in real time — subject line, structure, tone, length and personalization — using models trained on billions of sales emails, and its newer product Ora is an AI sales agent that drafts email and pushes reasoned prospect research into Salesforce CRM records. Lavender is distributed as an end-user extension and a Salesforce integration rather than as a public developer API: as of this profile the company publishes no developer portal, no API reference, no OpenAPI definition, and no client SDKs. It is SOC 2 Type 2 certified and GDPR compliant. Lavender is backed by Norwest Venture Partners.'
image: https://cdn.prod.website-files.com/658433a0cbce340e298ba330/658433a0cbce340e298ba44f_webclip.jpg
layout: provider
modified: '2026-08-13'
name: Lavender
nav: Providers
network: true
overview: 'Lavender is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Email, Artificial Intelligence, and Sales Enablement.


  Lavender''s developer surface includes engineering blog, support, pricing, signup flow, YouTube channel, and 18 more developer resources.'
plans:
- name: Lavender Plans Pricing
  plan_count: 0
  slug: lavender-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lavender/lavender-2026-07-25T224733.png
security:
- kind: domain-security
  name: Lavender Domain Security
  slug: lavender-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Lavender Trust Center
  slug: lavender-trust-center
  summary_line: trust center published
slug: lavender
tags:
- Company
- Sales
- Email
- Artificial Intelligence
- Sales Enablement
- Sales Engagement
- CRM
- Browser Extension
- Productivity
website: https://www.lavender.ai
---

---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/donna/rate-limits/donna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/donna-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.askdonna.com
- group: company
  title: ''
  type: Blog
  url: https://www.askdonna.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.askdonna.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.askdonna.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.askdonna.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.askdonna.com/legal/privacy-policy
- group: build
  title: CRM and integrations
  type: Integrations
  url: https://www.askdonna.com/how-donna-works/crm-integrations
- group: operate
  title: ''
  type: Support
  url: https://www.askdonna.com/contact
- group: build
  title: Dealside BV (Donna's legal entity)
  type: GitHubOrganization
  url: https://github.com/dealside
- group: auth
  title: Donna Trust Center
  type: TrustCenter
  url: https://trust.askdonna.com
- group: auth
  title: ISO 27001, SOC 2, GDPR, CCPA
  type: Compliance
  url: https://trust.askdonna.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.askdonna.com
- group: agent
  href: https://artifacts.apis.io/donna/llms/donna-llms.txt
  title: Provider-published llms.txt (verbatim)
  type: LLMsTxt
  url: llms/donna-llms.txt
- group: design
  href: https://artifacts.apis.io/donna/lifecycle/donna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/donna-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/donna/plans/donna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/donna-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/donna/packages/donna-packages.yml
  title: ''
  type: Packages
  url: packages/donna-packages.yml
- group: design
  href: https://artifacts.apis.io/donna/conformance/donna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/donna-conformance.yml
- group: auth
  href: https://artifacts.apis.io/donna/security/donna-trust-center.yml
  title: Trust center artifact
  type: TrustCenter
  url: security/donna-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/donna/security/donna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donna-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/donna/terms/donna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/donna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/donna/privacy/donna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/donna/compliance/donna-compliance.yml
  title: ''
  type: Attestations
  url: compliance/donna-compliance.yml
- group: other
  href: https://artifacts.apis.io/donna/eligibility/donna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/donna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/donna/ai-preferences/donna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/donna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/donna/data-license/donna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/donna-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Donna ships only as an end-user SaaS product — full STEP 0b contract discovery across www/apex/app/docs hosts found no OpenAPI, no GraphQL, no MCP endpoint and no agent card, the marketing site has no /api, /docs or /developers route, and the company's own status page tracks four end-user surfaces (web app, mobile app, voice calling, notetaker) with no API component.
  evidence:
  - status: 404
    url: https://www.askdonna.com/developers
  - status: 404
    url: https://www.askdonna.com/openapi.json
  - status: 404
    url: https://www.askdonna.com/.well-known/agent-card.json
  - status: 522
    url: https://docs.askdonna.com/openapi.json
  - status: 200
    url: https://www.askdonna.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Donna is a voice-first, always-on AI assistant purpose-built for field sales teams, developed by Dealside and sold at askdonna.com. It automates the administrative work that surrounds selling in the field: preparing pre-meeting briefings, capturing and structuring meeting notes for both in-person and virtual calls, drafting follow-up emails and quotes, and writing captured data back into the CRM automatically. Donna integrates with the enterprise systems field reps already use, including Salesforce, HubSpot, Microsoft Dynamics 365, SAP, Outlook, and Google Calendar, and reports outcomes such as a 75% reduction in admin time, a 20% lift in sales conversion, and roughly 10x higher CRM adoption. Founded in 2024 by Nicolas Christiaen (CEO), Jonas Deprez (COO), and Xander Berkein (CTO), the company operates from Ghent, London, and New York and is backed by Point Nine, Frontline Ventures, Fortino Capital, Pitchdrive, and others. The platform is ISO 27001-certified and compliant with
  SOC 2, GDPR, and CCPA, with data encrypted in transit and never used to train AI models. Donna is a SaaS product and does not currently publish a public developer API, SDK, or MCP server surface; its only machine-readable public artifact is an llms.txt at askdonna.com, which describes the product for AI agents but exposes no callable operations.'
image: https://cdn.prod.website-files.com/68d14433cd550114f9ff7bf6/69e8bd055906bffcf55795e2_meta-image.png
layout: provider
modified: '2026-08-14'
name: Donna
nav: Providers
network: true
overview: 'Donna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Field Sales, and CRM.


  Donna''s developer surface includes engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: Donna Plans Pricing
  plan_count: 0
  slug: donna-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Donna Rate Limits
  slug: donna-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 17.9
      score: 16.4
      weight: 0.15
    base: 22.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 22.4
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donna/donna-2026-07-25T212251.png
security:
- kind: domain-security
  name: Donna Domain Security
  slug: donna-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Donna Trust Center
  slug: donna-trust-center
  summary_line: ISO 27001, SOC 2, GDPR, CCPA
slug: donna
tags:
- Company
- Artificial Intelligence
- Sales
- Field Sales
- CRM
- Sales Enablement
- Voice AI
- Productivity
- Software-as-a-Service
- AI Assistant
website: https://www.askdonna.com
---

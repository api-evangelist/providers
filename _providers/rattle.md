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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/rattle/plans/rattle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rattle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rattle/rate-limits/rattle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rattle-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.gorattle.com
- group: start
  title: ''
  type: Login
  url: https://app.gorattle.com/
- group: operate
  title: ''
  type: Support
  url: https://help.gorattle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.gorattle.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.gorattle.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.gorattle.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gorattle.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gorattle.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gorattle.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.gorattle.com/en/collections/7377751-weekly-release-notes
- group: operate
  href: https://artifacts.apis.io/rattle/changelog/rattle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rattle-changelog.yml
- group: agent
  href: https://artifacts.apis.io/rattle/llms/rattle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rattle-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://help.gorattle.com/llms.txt
- group: design
  href: https://artifacts.apis.io/rattle/conformance/rattle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rattle-conformance.yml
- group: design
  href: https://artifacts.apis.io/rattle/lifecycle/rattle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rattle-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/rattle/security/rattle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rattle-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.gorattle.com/security
- group: auth
  href: https://artifacts.apis.io/rattle/security/rattle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rattle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rattle/terms/rattle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rattle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rattle/privacy/rattle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rattle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rattle/compliance/rattle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rattle-compliance.yml
- group: other
  href: https://artifacts.apis.io/rattle/eligibility/rattle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rattle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rattle/ai-preferences/rattle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rattle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rattle/data-license/rattle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rattle-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Rattle (and its successor brand Von) ships only an end-user Slack/Teams app over a customer's own Salesforce tenant — api.gorattle.com does not resolve at all, and api.vonlabs.ai answers as a bare nginx origin that 404s /openapi.json, /swagger.json, /docs, /redoc, /api-docs, /mcp and every /.well-known path, so there is no developer portal, API reference, SDK, webhook catalog or machine-readable contract anywhere on either brand.
  evidence:
  - status: 404
    url: https://api.vonlabs.ai/openapi.json
  - status: 404
    url: https://www.gorattle.com/api
  - status: 404
    url: https://www.gorattle.com/developers
  - status: 404
    url: https://vonlabs.ai/.well-known/agent-card.json
  - status: 200
    url: https://help.gorattle.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Rattle is a sales-execution and revenue-workflow platform that positions itself as "the AI layer your CRM always needed," connecting Salesforce with Slack and Microsoft Teams so revenue teams can automate RevOps workflows, keep CRM data accurate, and surface deal insights in real time. AI features — Wizard, Smart Context, Meeting Intelligence, Deal Rooms, Board and Leaderboard — drive alerts, field auto-update, deal-risk assessment and call summarization from inside the chat client. In May 2026 the company rebranded its forward product to Von (vonlabs.ai), an "AI RevOps teammate" that connects to CRM, call recordings and the data warehouse; Rattle remains fully supported for existing customers. Rattle is backed by GV (Google Ventures), Insight Partners, Sequoia and Lightspeed. As of this enrichment pass neither Rattle nor Von exposes a public developer API, SDK, webhook catalog or API reference — probes of api.gorattle.com, api.vonlabs.ai and every documented host returned no
  machine-readable contract — so this profile captures the company's public web, help-center, release-note, security/compliance and operational-transparency surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rattle.png
layout: provider
modified: '2026-08-13'
name: Rattle
nav: Providers
network: true
overview: 'Rattle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Revenue Operations, CRM, and Salesforce.


  Rattle''s developer surface includes support, documentation, signup flow, engineering blog, changelog, and 21 more developer resources.'
plans:
- name: Rattle Plans Pricing
  plan_count: 0
  slug: rattle-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Rattle Rate Limits
  slug: rattle-rate-limits
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 26.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 27.0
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
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rattle/rattle-2026-09-02T152916.png
security:
- kind: domain-security
  name: Rattle Domain Security
  slug: rattle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Rattle Trust Center
  slug: rattle-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: rattle
tags:
- Company
- Sales
- Revenue Operations
- CRM
- Salesforce
- Slack
- Microsoft Teams
- Sales Automation
- Revenue Intelligence
- Workflow Automation
- Artificial Intelligence
website: https://www.gorattle.com
---

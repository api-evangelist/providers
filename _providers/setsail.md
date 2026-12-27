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
- group: operate
  href: https://artifacts.apis.io/setsail/rate-limits/setsail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/setsail-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.setsail.co/
- group: company
  title: ''
  type: Blog
  url: https://www.setsail.co/blog
- group: operate
  title: ''
  type: Support
  url: https://www.setsail.co/contact
- group: start
  title: ''
  type: Login
  url: https://app.setsail.co/splash
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.setsail.co/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoominfo.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoominfo.com/legal/terms-of-use
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.zoominfo.com/trust-center/your-privacy
- group: auth
  href: https://artifacts.apis.io/setsail/security/setsail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/setsail-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/setsail/security/setsail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/setsail-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.setsail.co/legal/vulnerability-reporting-policy
- group: design
  href: https://artifacts.apis.io/setsail/conformance/setsail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/setsail-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.setsail.co/faq/is-setsail-secure
- group: agent
  href: https://artifacts.apis.io/setsail/llms/setsail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/setsail-llms.txt
- group: commercial
  href: https://artifacts.apis.io/setsail/plans/setsail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/setsail-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/setsail/compliance/setsail-compliance.yml
  title: ''
  type: Attestations
  url: compliance/setsail-compliance.yml
coverage:
  checked: '2026-08-13'
  detail: SetSail ships only an end-user product — the sole SetSail-served HTTP API is the private backend of its own customer app at https://app.setsail.co/api/, which answers {"error":"Authentication Error"} with HTTP 401 on every path including /api/openapi.json, and none of the 365 URLs in the sitemap or the 104 public FAQ/knowledge-base pages is a developer portal, API reference or spec (they describe only the CRM, email and calendar APIs SetSail consumes).
  evidence:
  - status: 401
    url: https://app.setsail.co/api/openapi.json
  - status: 404
    url: https://www.setsail.co/openapi.json
  - status: 404
    url: https://www.setsail.co/developers
  - status: 404
    url: https://www.setsail.co/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: SetSail is a revenue-operations and sales-AI platform (now part of ZoomInfo) that automatically captures sales activity data from email, calendar, and contacts and syncs it to Salesforce, then layers AI-powered revenue intelligence on top of it, including MEDDIC deal analysis, meeting preparation, deal alerts, and performance coaching. Insights are delivered to sales reps and leaders through Slack, email, the browser, and Salesforce, and activity data can be routed to Snowflake, Databricks, Tableau, and Looker for analytics. SetSail does not publish a public developer API, developer portal, or OpenAPI at this time; this profile captures its public identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/setsail.png
layout: provider
modified: '2026-08-13'
name: SetSail
nav: Providers
network: true
overview: 'SetSail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Revenue Operations, Sales Intelligence, and Artificial Intelligence.


  SetSail''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: SetSail Plans Pricing
  plan_count: 0
  slug: setsail-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: SetSail Rate Limits
  slug: setsail-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 20.8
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/setsail/setsail-2026-09-02T155027.png
security:
- kind: domain-security
  name: SetSail Domain Security
  slug: setsail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SetSail Vulnerability Disclosure
  slug: setsail-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: setsail
tags:
- Company
- Sales
- Revenue Operations
- Sales Intelligence
- Artificial Intelligence
- CRM
- Salesforce
- Sales Enablement
website: https://www.setsail.co/
---

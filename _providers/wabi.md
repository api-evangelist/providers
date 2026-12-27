---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wabi does not publish a public developer API; the platform is a consumer AI mini‑app service.
  name: Wabi API
  slug: wabi-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wabi/llms/wabi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wabi-llms.txt
- group: other
  href: https://artifacts.apis.io/wabi/hosts/wabi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wabi-hosts.yml
- group: build
  href: https://artifacts.apis.io/wabi/integrations/wabi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wabi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wabi/vendors/wabi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wabi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://wabi.ai/support
- group: company
  title: ''
  type: BlogRSS
  url: https://wabi.ai/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://wabi.ai
- group: start
  title: ''
  type: SignUp
  url: https://wabi.ai/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wabi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wabi.ai/privacy
- group: auth
  href: https://artifacts.apis.io/wabi/security/wabi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wabi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wabi/terms/wabi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wabi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wabi/privacy/wabi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wabi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wabi/eligibility/wabi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wabi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wabi/ai-preferences/wabi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wabi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wabi/data-license/wabi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wabi-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Wabi provides a consumer AI mini‑app platform with no public developer API or documentation.
  evidence:
  - status: 200
    url: https://wabi.ai
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Wabi is a consumer AI mini-app platform — billed as "the first personal software platform" and a "YouTube of apps" — where anyone can create, discover, share, and remix AI-generated mini-apps from a single natural-language prompt while Wabi handles the underlying infrastructure, UI, hosting, and data. Founded by Eugenia Kuyda (founder of the AI companion app Replika) and backed by a roughly $20M pre-seed round (investors include Naval Ravikant, Garry Tan, Justin Kan, and Forerunner Ventures), Wabi is an invite/beta consumer product. As of this profile it publishes no public developer API, SDKs, OpenAPI, or developer documentation — only the consumer web app and its Terms/Privacy pages.
image: https://wabi.ai/opengraph-image.jpg
layout: provider
modified: '2026-10-06'
name: Wabi
nav: Providers
network: true
overview: 'Wabi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, App Builder, No-Code, and Personal Software.


  Wabi''s developer surface includes support, signup flow, and 14 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 17.9
      score: 9.5
      weight: 0.15
    base: 15.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wabi/wabi-2026-09-02T170348.png
security:
- kind: domain-security
  name: Wabi Domain Security
  slug: wabi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wabi
tags:
- Company
- Artificial Intelligence
- App Builder
- No-Code
- Personal Software
- Mini Apps
- Consumer
- Generative AI
website: https://wabi.ai
---

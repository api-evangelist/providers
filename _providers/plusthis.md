---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Plusthis Webhooks
  slug: plusthis-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/plusthis/rate-limits/plusthis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plusthis-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://plusthis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kb.plusthis.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.plusthis.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.plusthis.com/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.plusthis.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plusthis.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.plusthis.com/register
- group: start
  title: ''
  type: Login
  url: https://www.plusthis.com/app-login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plusthis.com/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plusthis.com/privacy
- group: commercial
  href: https://artifacts.apis.io/plusthis/plans/plusthis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plusthis-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/plusthis/llms/plusthis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plusthis-llms.txt
- group: design
  href: https://artifacts.apis.io/plusthis/lifecycle/plusthis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plusthis-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/plusthis/packages/plusthis-packages.yml
  title: ''
  type: Packages
  url: packages/plusthis-packages.yml
- group: auth
  href: https://artifacts.apis.io/plusthis/security/plusthis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plusthis-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/plusthis/terms/plusthis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plusthis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plusthis/privacy/plusthis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plusthis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plusthis/eligibility/plusthis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plusthis-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: PlusThis is a no-code CRM add-on sold entirely through its own web app — there is no developer portal, no API reference and no signup for API credentials anywhere on plusthis.com, kb.plusthis.com or help.plusthis.com, and the host named api.plusthis.com is the application login rather than an API (it 404s every spec path and answers /v1 with a bare "OK").
  evidence:
  - status: 404
    url: https://api.plusthis.com/openapi.json
  - status: 200
    url: https://api.plusthis.com/v1
  - status: 0
    url: https://developer.plusthis.com/
  - status: 0
    url: https://docs.plusthis.com/
  - status: 404
    url: https://www.plusthis.com/.well-known/api-catalog
  - status: 200
    url: https://help.plusthis.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: PlusThis is an Arizona-based marketing automation add-on company, founded in 2011, that sells a toolkit of roughly seventy no-code "tools" which bolt extra behaviour onto a CRM a business already runs — Keap (Infusionsoft), ActiveCampaign, Ontraport, HubSpot, Drip and HighLevel (GHL). The tools cover action links and smart links, countdown and evergreen-date scarcity, webinar and meeting connections (Zoom, GoToWebinar, WebinarJam, EverWebinar), scheduling connections (Calendly, Acuity), SMS sequences, field math and text formatting, contact validation and deduplication, Google Sheets and Drive export, Slack and DocuSign connections, and a Webhook Catcher that writes inbound third-party webhook payloads onto a CRM contact record. PlusThis is metered commercially on Active Tools and monthly Tool Runs rather than API calls, and it publishes no public developer API, no OpenAPI or other machine-readable contract, and no client SDKs — it is a consumer of other vendors' APIs rather
  than a producer of one.
image: https://d60ayi9p2ljnr.cloudfront.net/cms/assets/plusthis-icon-lg.png
layout: provider
modified: '2026-08-12'
name: PlusThis
nav: Providers
network: true
overview: 'PlusThis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Automation, Marketing, CRM, and Sales.


  The PlusThis catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  PlusThis'' developer surface includes documentation, support, engineering blog, pricing, signup flow, and 14 more developer resources.'
plans:
- name: PlusThis Plans Pricing
  plan_count: 7
  slug: plusthis-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: PlusThis Rate Limits
  slug: plusthis-rate-limits
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 34.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plusthis/plusthis-2026-09-02T151553.png
security:
- kind: domain-security
  name: PlusThis Domain Security
  slug: plusthis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plusthis
tags:
- Company
- Marketing Automation
- Marketing
- CRM
- Sales
- No-Code
- Automation
- Integration
- Webhook
- Email Marketing
- SMS
- Small Business
website: https://plusthis.com/
---

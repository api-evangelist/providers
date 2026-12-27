---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/i2x/plans/i2x-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/i2x-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://i2x.ai/blog/
- group: auth
  href: https://artifacts.apis.io/i2x/security/i2x-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/i2x-domain-security.yml
- group: design
  href: https://artifacts.apis.io/i2x/conformance/i2x-conformance.yml
  title: ''
  type: Conformance
  url: conformance/i2x-conformance.yml
- group: agent
  href: https://artifacts.apis.io/i2x/llms/i2x-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/i2x-llms.txt
- group: company
  title: ''
  type: Website
  url: https://i2x.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://i2x.ai/datenschutz.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://i2x.ai/nutzungsbedingungen.html
- group: operate
  title: ''
  type: Support
  url: https://i2x.ai/#contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/i2x-ai/
- group: commercial
  href: https://artifacts.apis.io/i2x/terms/i2x-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/i2x-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/i2x/privacy/i2x-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/i2x-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/i2x/eligibility/i2x-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/i2x-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/i2x/data-license/i2x-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/i2x-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: i2x sells an end-user contact-center SaaS and publishes no developer program at all — docs.i2x.ai has served a 52-byte nginx placeholder reading "Please stand by while configuration is in progress" since August 2023 and presents a self-signed certificate over HTTPS, while the only live API host, api.eu.i2x.ai, is the login-gated backend of the app.i2x.ai customer application (POST /organizations/v1/login) and returns a hard 404 on every specification and .well-known path.
  evidence:
  - status: 200
    url: http://docs.i2x.ai/
  - status: 404
    url: https://api.eu.i2x.ai/openapi.json
  - status: 404
    url: https://api.eu.i2x.ai/.well-known/agent-card.json
  - status: 404
    url: https://i2x-api.playground.dev.i2x.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'i2x is a German real-time AI platform for contact centers, built by i2x GmbH in Mönchengladbach. It provides live agent assistance that surfaces contextual recommendations during calls in under 0.4 seconds, including automatic detection of purchase signals and faster agent onboarding; full-coverage call analysis with automatic transcription plus quality, compliance, and sales-opportunity scoring across 100% of conversations; and voicebots for automated inbound/outbound telephony and virtual agent-training scenarios. The platform emphasizes DSGVO/GDPR compliance with EU-only hosting in German data centers, prepared works-council documentation, and EU AI Act alignment, positioning itself as an alternative to US-cloud-dependent conversation-intelligence tools. i2x publishes no developer program: no API reference, no OpenAPI/AsyncAPI/GraphQL specification, no SDK on any package registry, no public GitHub organization, no MCP server, no agent card, no status page and no pricing
  — the only commercial entry point is a demo-request form. A private, login-gated API host does exist at api.eu.i2x.ai serving the customer web application at app.i2x.ai, but it is undocumented and is not offered as an integration surface. This profile was surfaced as a portfolio company of hv-capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/i2x.png
layout: provider
modified: '2026-10-06'
name: i2x
nav: Providers
network: true
overview: 'i2x is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Conversation Intelligence, Contact Center, and Speech Recognition.


  i2x''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: i2x Plans Pricing
  plan_count: 0
  slug: i2x-plans-pricing
random_paper: 35
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/i2x/i2x-2026-07-25T221936.png
security:
- kind: domain-security
  name: i2x Domain Security
  slug: i2x-domain-security
  summary_line: TLSv1.3 · DMARC
slug: i2x
tags:
- Company
- Ai Enterprise Software
- Conversation Intelligence
- Contact Center
- Speech Recognition
- Real-Time AI
- Sales Enablement
- Compliance
- Germany
website: https://i2x.ai/
---

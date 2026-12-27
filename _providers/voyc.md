---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Voyc's integration API, monitored on the public status page as "Voyc API v3" (Data Export) alongside "Voyc API" (Conversation Uploads & Reporting). The production host is api.app.voyc.ai, confirmed li
  name: Voyc API v3
  slug: voyc-api-v3
artifact_total: 9
asyncapis:
- description: ''
  name: Voyc Webhooks
  slug: voyc-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/voyc/security/voyc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voyc-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://voyc.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.voyc.ai/en/
- group: operate
  title: ''
  type: Support
  url: https://www.voyc.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://voyc.ai/voyc-ai-blog-articles-case-studies-and-whitepapers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.voyc.ai/en/collections/2918818-getting-started-with-voyc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.voyc.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voyc.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voyc.ai/gdpr-privacy-notice/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voyc-ai
- group: start
  title: ''
  type: Login
  url: https://app.voyc.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.voyc.ai/
- group: auth
  title: ''
  type: Security
  url: https://trust.voyc.ai/
- group: auth
  href: https://artifacts.apis.io/voyc/security/voyc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voyc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voyc/security/voyc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyc-domain-security.yml
- group: design
  href: https://artifacts.apis.io/voyc/conformance/voyc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voyc-conformance.yml
- group: design
  href: https://artifacts.apis.io/voyc/lifecycle/voyc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voyc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voyc/asyncapi/voyc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/voyc-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/voyc/llms/voyc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyc-llms.txt
- group: auth
  href: https://artifacts.apis.io/voyc/authentication/voyc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voyc-authentication.yml
- group: design
  href: https://artifacts.apis.io/voyc/conventions/voyc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voyc-conventions.yml
- group: design
  href: https://artifacts.apis.io/voyc/errors/voyc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voyc-problem-types.yml
- group: build
  href: https://artifacts.apis.io/voyc/packages/voyc-packages.yml
  title: ''
  type: Packages
  url: packages/voyc-packages.yml
- group: commercial
  href: https://artifacts.apis.io/voyc/plans/voyc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voyc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/voyc/rate-limits/voyc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voyc-rate-limits.yml
coverage:
  checked: '2026-08-14'
  detail: Voyc runs a real production API at api.app.voyc.ai — /v3/organisation/ answers a live 403 not_authenticated — but ships no public reference, OpenAPI, portal or SDK anywhere; the integration documentation is handed to customers during onboarding, so the only public trace of the API is a component name on the incident.io status page.
  evidence:
  - status: 403
    url: https://api.app.voyc.ai/v3/organisation/
  - status: 404
    url: https://api.app.voyc.ai/openapi.json
  - status: 404
    url: https://voyc.ai/api/
  - status: 404
    url: https://voyc.ai/developers/
  - status: 200
    url: https://help.voyc.ai/en/
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Voyc is a conversation intelligence and compliance monitoring platform for regulated industries such as financial services and insurance. The platform automatically monitors 100% of contact centre interactions using speech analytics AI, flagging high-risk cases, complaints, and vulnerable customers in near real time, automating QA review, and producing the management information firms need to evidence regulatory compliance (including FCA Consumer Duty). Calls reach Voyc from telephony platforms like Twilio, Genesys, Five9, RingCentral, Aircall, Amazon Connect, and Talkdesk via SFTP or API, and a Voyc API (v3) supports conversation uploads and data export alongside webhooks.
finops:
- has_sources: true
  method: derived
  name: Voyc Finops
  primary_unit: ''
  service_category: ''
  slug: voyc-finops
  template: true
image: https://github.com/voyc-ai.png
layout: provider
modified: '2026-08-14'
name: Voyc
nav: Providers
network: true
overview: 'Voyc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversation Intelligence, Compliance, Call Monitoring, and Speech Analytics.


  The Voyc catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Voyc''s developer surface includes documentation, support, engineering blog, getting-started guide, authentication, and 20 more developer resources.'
plans:
- name: Voyc Plans Pricing
  plan_count: 0
  slug: voyc-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Voyc Rate Limits
  slug: voyc-rate-limits
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    base: 36.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.3
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 38.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voyc/voyc-2026-08-17T082827.png
security:
- kind: authentication
  name: Voyc Authentication
  slug: voyc-authentication
  summary_line: cookie-session/api-token · 2 schemes
- kind: domain-security
  name: Voyc Domain Security
  slug: voyc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Voyc Vulnerability Disclosure
  slug: voyc-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Voyc Trust Center
  slug: voyc-trust-center
  summary_line: SOC 2
slug: voyc
tags:
- Company
- Conversation Intelligence
- Compliance
- Call Monitoring
- Speech Analytics
- Contact Center
- Financial Services
- Artificial Intelligence
website: https://voyc.ai/
---

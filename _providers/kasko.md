---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the KASKO insurance platform. All platform functionality and data is accessible via the API, covering the Quote, Offer, Payment and Policy insurance transaction flow plus a Data API for d
  name: KASKO REST API
  slug: kasko-rest-api
artifact_total: 5
asyncapis:
- description: ''
  name: Kasko Webhooks
  slug: kasko-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kasko.io/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.kasko.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kasko.io/kasko-api-documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kasko.io/kasko-api-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kasko.io/kasko-api-documentation/rest-api/introduction.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kasko.io/kasko-api-documentation/rest-api/getting-started.md
- group: company
  title: ''
  type: Blog
  url: https://www.kasko.io/insights
- group: operate
  title: ''
  type: Support
  url: https://www.kasko.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kasko.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kasko.io/privacy-notice
- group: agent
  href: https://artifacts.apis.io/kasko/llms/kasko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kasko-llms.txt
- group: agent
  href: https://artifacts.apis.io/kasko/mcp/kasko-mcp.yml
  title: KASKO Site MCP (Wix) manifest
  type: MCPServer
  url: mcp/kasko-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kasko/authentication/kasko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kasko-authentication.yml
- group: design
  href: https://artifacts.apis.io/kasko/conventions/kasko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kasko-conventions.yml
- group: design
  href: https://artifacts.apis.io/kasko/errors/kasko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kasko-problem-types.yml
- group: start
  href: https://artifacts.apis.io/kasko/sandbox/kasko-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kasko-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kasko/components/kasko-components.yml
  title: ''
  type: Components
  url: components/kasko-components.yml
- group: design
  href: https://artifacts.apis.io/kasko/asyncapi/kasko-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kasko-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kasko/conformance/kasko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kasko-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.kasko.io
- group: design
  href: https://artifacts.apis.io/kasko/data-model/kasko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kasko-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kasko/security/kasko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kasko-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kasko/terms/kasko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kasko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kasko/privacy/kasko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kasko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kasko/compliance/kasko-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kasko-compliance.yml
- group: other
  href: https://artifacts.apis.io/kasko/eligibility/kasko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kasko-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kasko/ai-preferences/kasko-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kasko-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kasko/data-license/kasko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kasko-data-license.yml
created: '2026-07-17'
description: KASKO is an InsurTech-as-a-Service provider offering a modular, no-/low-code platform that helps insurers, MGAs, reinsurers, and brokers design, launch, and operate digital insurance products end to end. Its full insurance operating stack exposes platform functionality and data through a REST API (Quote, Offer, Payment, Policy and Data resources), an embeddable KASKO JS widget for front-end distribution, and account-level signed webhooks. KASKO also provides EU/UK market-access and licensing support, advisory, and recruitment services, and is ISO 27001 certified and co-funded by the European Union.
image: https://static.wixstatic.com/media/660ad6_7730ccc446d245348dc0376d978ac52f~mv2.png
layout: provider
mcp_servers:
- description: 'The KASKO marketing site (www.kasko.io) is built on Wix and exposes a live, unauthenticated Wix Site MCP endpoint advertised in its /llms.txt. The server provides Wix''s generic site tools for agentic '
  name: KASKO Site MCP (Wix) manifest
  slug: kasko-site
modified: '2026-10-06'
name: Kasko
nav: Providers
network: true
overview: 'Kasko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Insurance API, and Policy Management.


  The Kasko catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Kasko''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 21 more developer resources.'
random_paper: 17
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 16.6
      score: 24.0
      weight: 0.15
    base: 41.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.55
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 42.5
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kasko/kasko-2026-07-25T223521.png
security:
- kind: authentication
  name: Kasko Authentication
  slug: kasko-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Kasko Domain Security
  slug: kasko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kasko
tags:
- Company
- Insurance
- Insurtech
- Insurance API
- Policy Management
- Payments
- Webhook
- Embedded Insurance
- No-Code
website: https://www.kasko.io
---

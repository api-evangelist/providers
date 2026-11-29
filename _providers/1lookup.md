---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-11-28'
api_count: 3
apis:
- description: 'RESTful API over HTTPS covering all 1Lookup products (phone/email/IP validation, fraud, enrichment, B2B data, SEO intelligence). API-key Bearer auth (sk_live_ keys, organization-scoped), JSON bodies, '
  name: 1Lookup REST API
  slug: 1lookup-rest-api
- description: First-party hosted/remote MCP connector with OAuth 2.1 auth (authorization code + PKCE, dynamic client registration, single `lookup` scope) exposing 5 tools (validate_phone, verify_email, ip_lookup, b
  name: 1Lookup MCP Server
  slug: 1lookup-mcp-server
- description: Machine-readable content indexes (llms.txt and llms-full.txt) for AI and answer engines, indexing the free tools, every product page, the comparison pages and the key site sections.
  name: 1Lookup LLMs Index
  slug: 1lookup-llms-index
artifact_total: 18
asyncapis:
- description: ''
  name: 1Lookup Webhooks
  slug: 1lookup-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.1lookup.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://app.1lookup.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://app.1lookup.io/api#endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://app.1lookup.io/api#getting-started
- group: company
  title: ''
  type: Website
  url: https://www.1lookup.io
- group: company
  title: ''
  type: Blog
  url: https://www.1lookup.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.1lookup.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.1lookup.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.1lookup.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.1lookup.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.1lookup.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1lookup.io/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://www.1lookup.io/faq
- group: other
  title: ''
  type: Glossary
  url: https://www.1lookup.io/glossary
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/1lookup
- group: company
  title: ''
  type: Twitter
  url: https://x.com/1LookupApp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@1LookupApp
- group: auth
  href: https://artifacts.apis.io/1lookup/authentication/1lookup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1lookup-authentication.yml
- group: auth
  href: https://artifacts.apis.io/1lookup/scopes/1lookup-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1lookup-scopes.yml
- group: design
  href: https://artifacts.apis.io/1lookup/conventions/1lookup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1lookup-conventions.yml
- group: design
  href: https://artifacts.apis.io/1lookup/errors/1lookup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1lookup-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/1lookup/rate-limits/1lookup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1lookup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1lookup/plans/1lookup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1lookup-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/1lookup/lifecycle/1lookup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1lookup-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1lookup/conformance/1lookup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1lookup-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.1lookup.io/security
- group: auth
  href: https://artifacts.apis.io/1lookup/security/1lookup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/1lookup-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.1lookup.io/security
- group: auth
  href: https://artifacts.apis.io/1lookup/security/1lookup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/1lookup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/1lookup/security/1lookup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1lookup-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/1lookup/well-known/1lookup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1lookup-well-known.yml
- group: build
  href: https://artifacts.apis.io/1lookup/packages/1lookup-packages.yml
  title: ''
  type: Packages
  url: packages/1lookup-packages.yml
- group: start
  href: https://artifacts.apis.io/1lookup/sandbox/1lookup-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/1lookup-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/1lookup/mcp/1lookup-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1lookup-mcp.yml
- group: build
  href: https://artifacts.apis.io/1lookup/mcp/1lookup-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/1lookup-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/1lookup/llms/1lookup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1lookup-llms.txt
- group: agent
  href: https://artifacts.apis.io/1lookup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/1lookup/conventions/1lookup-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/1lookup-conventions.yml
- group: design
  href: https://artifacts.apis.io/1lookup/asyncapi/1lookup-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/1lookup-webhooks.yml
- group: design
  href: https://artifacts.apis.io/1lookup/data-model/1lookup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1lookup-data-model.yml
- group: build
  href: https://artifacts.apis.io/1lookup/examples/1lookup-examples.yml
  title: ''
  type: Examples
  url: examples/1lookup-examples.yml
- group: commercial
  href: https://artifacts.apis.io/1lookup/terms/1lookup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1lookup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1lookup/privacy/1lookup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1lookup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1lookup/compliance/1lookup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/1lookup-compliance.yml
- group: other
  href: https://artifacts.apis.io/1lookup/eligibility/1lookup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1lookup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/1lookup/ai-preferences/1lookup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/1lookup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/1lookup/data-license/1lookup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1lookup-data-license.yml
created: '2026-08-08'
description: 1Lookup is a self-serve data verification and enrichment platform for SMBs, exposing more than forty products through a single REST API and one universal credit balance. It validates phone numbers (line type, carrier, HLR reachability, number portability, DNC status, spam/scam reputation, fraud score), email addresses (syntax, MX, deliverability, disposable and role-based detection) and IP addresses (geolocation, VPN/proxy/Tor and datacenter detection), then extends into B2B company and contact data (firmographics, prospect and account search, contact append, skip trace), SEO and web intelligence (domain authority, backlinks, keyword metrics, audience reports, SERP and website scraping), social and media lookups, property data and audio transcription. The same engine powers a web dashboard with batch CSV validation, roughly twenty-five free rate-limited browser tools, and a first-party hosted MCP connector authorized with OAuth 2.1 that gives AI agents five of the core tools
  without an API key.
finops:
- has_sources: true
  method: derived
  name: 1Lookup Finops
  primary_unit: lookup credits
  service_category: ''
  slug: 1lookup-finops
  template: false
image: https://www.1lookup.io/images/featured/pages/homepage.png
layout: provider
mcp_servers:
- description: ''
  name: 1Lookup MCP Server
  slug: mcp
modified: '2026-08-14'
name: 1Lookup
nav: Providers
network: true
overview: '1Lookup is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Phone Validation, Email Verification, IP Intelligence, Fraud and Risk, and Data Enrichment.


  The 1Lookup catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  1Lookup''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 40 more developer resources.'
plans:
- name: 1Lookup Plans Pricing
  plan_count: 5
  slug: 1lookup-plans-pricing
- name: 1Lookup Price Estimates
  plan_count: 0
  slug: 1lookup-price-estimates
random_paper: 13
rate_limits:
- limit_count: 6
  name: 1Lookup Rate Limits
  slug: 1lookup-rate-limits
scopes:
- name: 1Lookup Scopes
  scope_count: 1
  slug: 1lookup-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    base: 60.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.28
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.0
    catalog_earned_first_party: 24.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 45.3
    developer_ergonomics: 66.1
    discoverability: 81.7
    operational_transparency: 45.2
  previous_composite: 65.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/1lookup/1lookup-2026-08-17T080542.png
security:
- kind: authentication
  name: 1Lookup Authentication
  slug: 1lookup-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: 1Lookup Domain Security
  slug: 1lookup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 1Lookup Vulnerability Disclosure
  slug: 1lookup-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: 1Lookup Trust Center
  slug: 1lookup-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Clean a whole contact list with a bulk job
  slug: 1lookup-bulk-list-hygiene
- name: Enrich a company domain into firmographics and reachable contacts
  slug: 1lookup-enrich-company-and-contact
- name: Run a bulk validation job safely, with idempotent retries and a signed callback
  slug: 1lookup-run-a-safe-bulk-job
- name: Validate a contact before you dial, text or email it
  slug: 1lookup-validate-contact-before-outreach
slug: 1lookup
tags:
- Phone Validation
- Email Verification
- IP Intelligence
- Fraud and Risk
- Data Enrichment
- B2B contact & company data
- SEO / web analytics
- Audio Transcription
- MCP / agent-native
- REST API
website: https://www.1lookup.io
---

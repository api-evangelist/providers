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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Rhino Agentic Access
  operation_count: 12
  slug: rhino-agentic-access
  summary_line: 12 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.prod.sayrhino.com
  baseurl_source: declared
  description: The Authentication API from Rhino — 1 operation(s) for authentication.
  name: Rhino Authentication API
  slug: rhino-authentication-api
- baseURL: https://api.prod.sayrhino.com
  baseurl_source: declared
  description: The PartnerApi::V2::Test::Resident API from Rhino — 1 operation(s) for partnerapi::v2::test::resident.
  name: Rhino Partner Api::V2::Test::Resident API
  slug: rhino-partnerapi-v2-test-resident-api
- baseURL: https://api.prod.sayrhino.com
  baseurl_source: declared
  description: The PartnerApi::V2::Test::SayrhinoUser API from Rhino — 1 operation(s) for partnerapi::v2::test::sayrhinouser.
  name: Rhino Partner Api::V2::Test::Sayrhino User API
  slug: rhino-partnerapi-v2-test-sayrhinouser-api
- baseURL: https://api.prod.sayrhino.com
  baseurl_source: declared
  description: The Prospects API from Rhino — 2 operation(s) for prospects.
  name: Rhino Prospects API
  slug: rhino-prospects-api
- baseURL: https://api.prod.sayrhino.com
  baseurl_source: declared
  description: The Webhooks API from Rhino — 5 operation(s) for webhooks.
  name: Rhino Webhooks API
  slug: rhino-webhooks-api
artifact_total: 19
asyncapis:
- description: ''
  name: Rhino Webhooks
  slug: rhino-webhooks
collections:
- collection_type: open
  name: SayRhino Partner Authentication API
  slug: open-rhino-authentication-api
- collection_type: open
  name: SayRhino Partner API
  slug: open-rhino-partner-api
- collection_type: open
  name: SayRhino Partner Partner Api::V2::Test::Resident API
  slug: open-rhino-partnerapi-v2-test-resident-api
- collection_type: open
  name: SayRhino Partner Partner Api::V2::Test::Sayrhino User API
  slug: open-rhino-partnerapi-v2-test-sayrhinouser-api
- collection_type: open
  name: SayRhino Partner Prospects API
  slug: open-rhino-prospects-api
- collection_type: open
  name: SayRhino Partner Webhooks API
  slug: open-rhino-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/rhino/capabilities/rhino-capability-edges.yml
  title: Rhino Business Capability Map
  type: CapabilityMap
  url: capabilities/rhino-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rhino/agentic-access/rhino-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rhino-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rhino/security/rhino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhino-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rhino/authentication/rhino-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rhino-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.sayrhino.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.prod.sayrhino.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.prod.sayrhino.com/docs
- group: operate
  title: ''
  type: Support
  url: https://support.sayrhino.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.sayrhino.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sayrhino
- group: start
  title: ''
  type: SignUp
  url: https://www.sayrhino.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://portal.sayrhino.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sayrhino.com/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sayrhino.com/privacy_policy
- group: company
  title: ''
  type: Careers
  url: https://careers.sayrhino.com
- group: commercial
  title: ''
  type: Licenses
  url: https://www.sayrhino.com/licenses
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/rhino_stock/
- group: design
  href: https://artifacts.apis.io/rhino/conventions/rhino-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rhino-conventions.yml
- group: design
  href: https://artifacts.apis.io/rhino/conventions/rhino-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rhino-conventions.yml
- group: design
  href: https://artifacts.apis.io/rhino/errors/rhino-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rhino-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rhino/data-model/rhino-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rhino-data-model.yml
- group: build
  href: https://artifacts.apis.io/rhino/examples/rhino-examples.yml
  title: ''
  type: Examples
  url: examples/rhino-examples.yml
- group: design
  href: https://artifacts.apis.io/rhino/asyncapi/rhino-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rhino-webhooks.yml
- group: start
  href: https://artifacts.apis.io/rhino/sandbox/rhino-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rhino-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rhino/lifecycle/rhino-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rhino-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rhino/conformance/rhino-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rhino-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rhino/security/rhino-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rhino-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rhino/security/rhino-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rhino-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/rhino/mcp/rhino-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rhino-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rhino/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rhino/llms/rhino-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rhino-llms.txt
- group: other
  href: https://artifacts.apis.io/rhino/overlays/rhino-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rhino-partner-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/rhino/terms/rhino-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rhino-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rhino/privacy/rhino-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rhino-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rhino/eligibility/rhino-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rhino-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rhino/ai-preferences/rhino-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rhino-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rhino/data-license/rhino-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rhino-data-license.yml
created: '2026-08-02'
description: Rhino (SayRhino) is a New York based insurtech that replaces the traditional cash security deposit with low-cost security deposit insurance, alongside cash deposit management, renters insurance and a renter guarantee product. Founded in 2017 and now operating alongside Jetty, Rhino sells through property owners and managers across the United States and integrates with the major property management systems including Yardi, RealPage, Entrata, Rent Manager, MRI and Salesforce. Its public machine-readable surface is the SayRhino Partner API (v2) — an OAuth 2.0 client-credentials REST API, documented with a live OpenAPI 3.0.3 definition and a Redoc reference, for creating and updating insurance prospects, reading eligibility offers and coverage, and managing webhook endpoints and deliveries across fifteen prospect, policy, policy-application and delinquency events.
image: https://www.sayrhino.com/assets/rhino_favicon_website_144x144-b7265da417b6731f322eeccf89a6313a3387099dd046a807b4cabe32db0d228e.png
layout: provider
modified: '2026-08-02'
name: Rhino
nav: Providers
network: true
overview: 'Rhino publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Partner Api::V2::Test::Resident API, Partner Api::V2::Test::Sayrhino User API, and 2 more. Tagged areas include Insurance, Insurtech, Real Estate, Property Management, and Rentals.


  The Rhino catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rhino''s developer surface includes authentication, documentation, API reference, support, engineering blog, signup flow, code examples, and 30 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Rhino API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: rhino-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 16.6
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.45
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/rhino/rhino-2026-08-17T081558.png
security:
- kind: authentication
  name: Rhino Authentication
  slug: rhino-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Rhino Domain Security
  slug: rhino-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rhino Vulnerability Disclosure
  slug: rhino-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: Enroll a renter prospect with Rhino
  slug: rhino-enroll-a-prospect
  url: https://artifacts.apis.io/rhino/skills/rhino-enroll-a-prospect.md
- name: Receive and reconcile Rhino webhook events
  slug: rhino-receive-webhook-events
  url: https://artifacts.apis.io/rhino/skills/rhino-receive-webhook-events.md
slug: rhino
tags:
- Insurance
- Insurtech
- Real Estate
- Property Management
- Rentals
- Security Deposits
- Renters Insurance
- Webhook
- Partner API
website: https://www.sayrhino.com/
---

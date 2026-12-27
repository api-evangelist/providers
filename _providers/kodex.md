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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Real-time verification of law enforcement requesters. Pass a requester email address to the lookup endpoint and receive the agent's standing, their agency's status, and the domain's risk level, checke
  name: Kodex Verification API
  slug: verification-api
- description: 'The Request Portal (Targets / Data Production) API creates and manages data requests and automates producing data on verified requests — targets, attachments, and messages. Published endpoint: GET /v1'
  name: Kodex Request Portal API
  slug: request-portal-api
artifact_total: 6
asyncapis:
- description: ''
  name: Kodex Webhooks
  slug: kodex-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.kodexglobal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kodexapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kodexapi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kodexapi.com/request-portal/reference/request-api
- group: other
  title: ''
  type: ProductOverview
  url: https://www.kodexglobal.com/api
- group: company
  title: ''
  type: Blog
  url: https://www.kodexglobal.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.kodexglobal.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/albatross-technologies
- group: start
  title: ''
  type: SignUp
  url: https://www.kodexglobal.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.kodexglobal.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kodexglobal.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kodexglobal.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kodexglobal.com/
- group: auth
  title: ''
  type: Security
  url: https://www.kodexglobal.com/.well-known/security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.kodexglobal.com/security-compliance
- group: auth
  href: https://artifacts.apis.io/kodex/authentication/kodex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kodex-authentication.yml
- group: design
  href: https://artifacts.apis.io/kodex/conventions/kodex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kodex-conventions.yml
- group: design
  href: https://artifacts.apis.io/kodex/lifecycle/kodex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kodex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kodex/changelog/kodex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kodex-changelog.yml
- group: design
  href: https://artifacts.apis.io/kodex/conformance/kodex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kodex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kodex/well-known/kodex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kodex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kodex/well-known/kodex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kodex-security.txt
- group: auth
  href: https://artifacts.apis.io/kodex/security/kodex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kodex/security/kodex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kodex-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/kodex/asyncapi/kodex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kodex-webhooks.yml
- group: start
  href: https://artifacts.apis.io/kodex/sandbox/kodex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kodex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kodex/components/kodex-components.yml
  title: ''
  type: Components
  url: components/kodex-components.yml
- group: build
  href: https://artifacts.apis.io/kodex/integrations/_index.yml
  title: ''
  type: Integrations
  url: integrations/_index.yml
- group: agent
  href: https://artifacts.apis.io/kodex/mcp/kodex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kodex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kodex/llms/kodex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodex-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kodex/terms/kodex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kodex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kodex/privacy/kodex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kodex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kodex/compliance/kodex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kodex-compliance.yml
- group: other
  href: https://artifacts.apis.io/kodex/eligibility/kodex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kodex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kodex/ai-preferences/kodex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kodex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kodex/data-license/kodex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kodex-data-license.yml
created: '2026-07-17'
description: 'Kodex (Albatross Technologies) operates the Kodex Global Network, a platform for managing law enforcement and government data requests — subpoenas, warrants, and emergency disclosure requests — for crypto exchanges, fintechs, banks, and telecommunications companies. The platform covers request intake and automation, requester verification against a network of 15K+ government agencies, threat intelligence, encrypted data production and delivery, cost recovery, and transparency reporting. Kodex exposes the same network programmatically through the Kodex API: a Verification API for real-time requester lookups, a Targets (Data Production) API for automating production on verified requests, and status webhooks for agent credential changes. Developer documentation is published on ReadMe at docs.kodexapi.com as two projects — Request Portal and Verifications API — both authenticated with scoped organization API keys sent in an X-API-Key header.'
image: https://files.readme.io/e8089f1952ef71694a5e2b27b67dd3f885d17bd265d6c6232d9a47fac9308d93-Kodex_PrimaryLogo_COLOR.png
layout: provider
modified: '2026-07-19'
name: Kodex
nav: Providers
network: true
overview: 'Kodex is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Law Enforcement, Compliance, Legal, and Identity Verification.


  The Kodex catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Kodex''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, changelog, and 29 more developer resources.'
random_paper: 19
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.67
      facet: regulatory
      mean: 13.3
      score: 37.8
      weight: 0.15
    base: 44.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.45
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 48.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodex/kodex-2026-07-25T224044.png
security:
- kind: authentication
  name: Kodex Authentication
  slug: kodex-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Kodex Domain Security
  slug: kodex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kodex Vulnerability Disclosure
  slug: kodex-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kodex
tags:
- Company
- Law Enforcement
- Compliance
- Legal
- Identity Verification
- Government
- Security
- Threat Intelligence
- Data Requests
- Trust and Safety
website: https://www.kodexglobal.com/
---

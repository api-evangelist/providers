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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-11-28'
api_count: 2
apis:
- baseURL: https://client-api.arkoselabs.com
  baseurl_source: contract
  description: Edge risk assessment
  name: Arkose Labs Edge API
  slug: arkose-labs-edge-api
- baseURL: https://verify-api.arkoselabs.com
  baseurl_source: declared
  conformant_ops: 0
  description: Machine-readable request/response schemas
  name: Arkose Labs Schema API
  slug: arkose-labs-schema-api
- baseURL: https://verify-api.arkoselabs.com
  baseurl_source: declared
  description: Session verification
  name: Arkose Labs Verify API
  slug: arkose-labs-verify-api
artifact_total: 12
collections:
- collection_type: open
  name: Arkose Labs Edge API
  slug: open-arkose-labs-edge-api
- collection_type: open
  name: Arkose Labs Edge Schema API
  slug: open-arkose-labs-schema-api
- collection_type: open
  name: Arkose Labs Edge Verify API
  slug: open-arkose-labs-verify-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.arkoselabs.com/
- group: auth
  href: https://artifacts.apis.io/arkose-labs/security/arkose-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arkose-labs-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.arkoselabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.arkoselabs.com/docs/arkose-labs-api-guide
- group: docs
  title: ''
  type: APIReference
  url: https://developer.arkoselabs.com/docs/verify-request-and-response-schemas
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.arkoselabs.com/docs/arkose-labs-platform-quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.arkoselabs.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.arkoselabs.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.arkoselabs.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arkoselabs.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arkoselabs.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arkoselabs.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.arkoselabs.com/docs/end-of-life-communications
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/arkose_labs
- group: agent
  href: https://artifacts.apis.io/arkose-labs/llms/arkose-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arkose-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/arkose-labs/authentication/arkose-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arkose-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/arkose-labs/lifecycle/arkose-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arkose-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arkose-labs/errors/arkose-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arkose-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arkose-labs/conventions/arkose-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arkose-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/arkose-labs/conformance/arkose-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arkose-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/arkose-labs/data-model/arkose-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arkose-labs-data-model.yml
- group: agent
  href: https://artifacts.apis.io/arkose-labs/mcp/arkose-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/arkose-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arkose-labs/well-known/arkose-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arkose-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/arkose-labs/overlays/arkose-labs-verify-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arkose-labs-verify-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/arkose-labs/security/arkose-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arkose-labs-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/arkose-labs/terms/arkose-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arkose-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arkose-labs/privacy/arkose-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arkose-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arkose-labs/eligibility/arkose-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arkose-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arkose-labs/ai-preferences/arkose-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arkose-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arkose-labs/data-license/arkose-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arkose-labs-data-license.yml
created: '2026-07-17'
description: Arkose Labs is a bot management and account-security platform (the Arkose Bot Manager / Titan platform) that protects login, registration, and other high-value user flows from bots, fraud, and abuse. It combines a client-side detection engine and adaptive Enforcement Challenge with a server-side Verify API that returns a risk assessment (risk band, score, telltales, IP / device / email intelligence, and agent trust) for every session, plus a lightweight server-side Edge API for surfaces where client JavaScript cannot run. The developer surface includes the Verify API v4, Edge API, Truth Data and Retroactive Attack Insights APIs, mobile SDKs (Android, iOS, React Native), CDN integrations (Akamai, Cloudflare, Fastly), and a public status page.
image: https://www.arkoselabs.com/wp-content/uploads/2023/03/arkose-labs-logo.svg
json_schemas:
- name: Arkose Labs Verify Request
  property_count: 4
  slug: arkose-labs-verify-request
- name: Arkose Labs Verify Response
  property_count: 0
  slug: arkose-labs-verify-response
layout: provider
modified: '2026-07-18'
name: Arkose Labs
nav: Providers
network: true
overview: 'Arkose Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Edge API, Schema API, and Verify API. Tagged areas include Company, Enterprise, Security, Bot Management, and Fraud Prevention.


  The Arkose Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Arkose Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 24 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Arkose Labs API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: arkose-labs-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.37
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 13.8
    developer_ergonomics: 57.1
    discoverability: 73.2
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arkose-labs/arkose-labs-2026-07-25T201203.png
security:
- kind: authentication
  name: Arkose Labs Authentication
  slug: arkose-labs-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Arkose Labs Domain Security
  slug: arkose-labs-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arkose Labs Vulnerability Disclosure
  slug: arkose-labs-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: arkose-labs
tags:
- Company
- Enterprise
- Security
- Bot Management
- Fraud Prevention
- Authentication
- Account Security
- Bot Detection
- Risk Scoring
- CAPTCHA
website: https://www.arkoselabs.com/
---

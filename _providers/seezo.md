---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 15.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://seezo.io/
- group: company
  title: ''
  type: Blog
  url: https://seezo.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.seezo.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seezo.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seezo.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/seezo/security/seezo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seezo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.seezo.io/
- group: auth
  title: ''
  type: Security
  url: https://seezo.io/vulnerability-disclosure-program
- group: auth
  href: https://artifacts.apis.io/seezo/security/seezo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seezo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seezo/authentication/seezo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seezo-authentication.yml
- group: agent
  href: https://artifacts.apis.io/seezo/well-known/seezo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seezo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/seezo/security/seezo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seezo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/seezo/conformance/seezo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seezo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seezo/llms/seezo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seezo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/seezo/terms/seezo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seezo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seezo/privacy/seezo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seezo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seezo/compliance/seezo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seezo-compliance.yml
- group: other
  href: https://artifacts.apis.io/seezo/eligibility/seezo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seezo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seezo/data-license/seezo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seezo-data-license.yml
created: '2026-07-17'
description: Seezo is an automated, AI-powered security design review platform. It analyzes design documents and product requirement docs (PRDs) to generate explainable, consistent, and contextual security requirements — threat models, data-flow diagrams, and component maps — before developers begin coding, then routes those requirements into the tools engineering teams already use (Jira, GitHub, Slack, Confluence, Linear, ServiceNow, and more). Seezo is SOC 2 and ISO 27001 certified. It does not currently publish a public developer API, SDKs, or an OpenAPI definition; its OAuth surface authenticates users of the Seezo web app.
image: https://framerusercontent.com/assets/w3DTWdd9nW72eDXAyRElIJMMHFo.jpg
layout: provider
modified: '2026-07-21'
name: Seezo
nav: Providers
network: true
overview: 'Seezo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Security, Application Security, and Threat Modeling.


  Seezo''s developer surface includes engineering blog, signup flow, authentication, and 16 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 20.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.39
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 23.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seezo/seezo-2026-09-02T154810.png
security:
- kind: authentication
  name: Seezo Authentication
  slug: seezo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Seezo Domain Security
  slug: seezo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Seezo Vulnerability Disclosure
  slug: seezo-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Seezo Trust Center
  slug: seezo-trust-center
  summary_line: SOC 2, ISO 27001
slug: seezo
tags:
- Company
- Artificial Intelligence
- Security
- Application Security
- Threat Modeling
- Security Design Review
- Developer Tools
- DevSecOps
website: https://seezo.io/
---

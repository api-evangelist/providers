---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 26.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.articulate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://id.articulate.com/.well-known/openid-configuration
- group: docs
  title: ''
  type: Documentation
  url: https://www.articulatesupport.com/
- group: operate
  title: ''
  type: Support
  url: https://www.articulatesupport.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.articulate.com/
- group: company
  title: ''
  type: Blog
  url: https://www.articulate.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.articulate.com/360/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.articulate.com/360/trial/
- group: start
  title: ''
  type: Login
  url: https://id.articulate.com/redirect/360
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.articulate.com/360-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.articulate.com/trust/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.articulatestatus.com/
- group: auth
  href: https://artifacts.apis.io/articulate/security/articulate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/articulate-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.articulate.com/trust/
- group: auth
  title: ''
  type: Security
  url: https://www.articulate.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/articulate/authentication/articulate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/articulate-authentication.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://id.articulate.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/articulate/scopes/articulate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/articulate-scopes.yml
- group: agent
  href: https://artifacts.apis.io/articulate/well-known/articulate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/articulate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/articulate/well-known/articulate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/articulate-security.txt
- group: auth
  href: https://artifacts.apis.io/articulate/security/articulate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/articulate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/articulate/security/articulate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/articulate-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/articulate/conformance/articulate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/articulate-conformance.yml
- group: design
  href: https://artifacts.apis.io/articulate/lifecycle/articulate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/articulate-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/articulate/llms/articulate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/articulate-llms.txt
- group: commercial
  href: https://artifacts.apis.io/articulate/terms/articulate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/articulate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/articulate/privacy/articulate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/articulate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/articulate/compliance/articulate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/articulate-compliance.yml
- group: other
  href: https://artifacts.apis.io/articulate/eligibility/articulate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/articulate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/articulate/ai-preferences/articulate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/articulate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/articulate/data-license/articulate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/articulate-data-license.yml
created: '2026-07-17'
description: Articulate is an AI-powered workplace-training platform for creating, collaborating on, and distributing e-learning at scale. Its Articulate 360 suite pairs Rise (web-based responsive authoring) and Storyline (desktop authoring for custom interactive content) with Review 360 (stakeholder feedback), Reach 360 (an integrated LMS for sharing and tracking training), Content Library 360, an agentic AI Assistant, and localization into 80+ languages. The platform serves 125,000+ organizations across 187 countries and 133 million learners. Articulate does not publish a public developer REST API; its programmatic surface is the id.articulate.com identity provider (OpenID Connect / OAuth 2.0, Okta-hosted) used for single sign-on, plus standards-based content interoperability (SCORM and xAPI) emitted by its authoring tools. Surfaced as a portfolio company of ICONIQ Capital.
image: https://www.articulate.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.articulate.com over HTTP; 2 tools listed.
  name: Articulate MCP Server
  slug: articulate
modified: '2026-07-18'
name: Articulate
nav: Providers
network: true
overview: 'Articulate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, E-Learning, LMS, and Training.


  Articulate''s developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 25 more developer resources.'
random_paper: 30
scopes:
- name: Articulate Scopes
  scope_count: 7
  slug: articulate-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.13
      facet: regulatory
      mean: 18.4
      score: 45.9
      weight: 0.15
    base: 32.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 58.3
    operational_transparency: 23.8
  previous_composite: 36.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/articulate/articulate-2026-07-25T201329.png
security:
- kind: authentication
  name: Articulate Authentication
  slug: articulate-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Articulate Domain Security
  slug: articulate-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Articulate Vulnerability Disclosure
  slug: articulate-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Articulate Trust Center
  slug: articulate-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR, CSA STAR
slug: articulate
tags:
- Company
- EdTech
- E-Learning
- LMS
- Training
- Course Authoring
- SSO
website: https://www.articulate.com/
---

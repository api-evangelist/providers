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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The customer-gated Infinitus backend API. Infinitus' own AI Agent Security Guide instructs customers to allowlist https://api.infinitusai.com on TCP 443 for "portal and backend API access". Probing co
  name: Infinitus Platform API
  slug: platform-api
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.infinitus.ai/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.infinitus.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.infinitus.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.infinitus.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.infinitus.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infinitus.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinitus.ai/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.infinitus.ai/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.infinitus.ai/security/
- group: auth
  href: https://artifacts.apis.io/infinitus/security/infinitus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infinitus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infinitus/security/infinitus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infinitus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infinitus/security/infinitus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinitus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/infinitus/llms/infinitus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinitus-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://support.infinitus.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infinitusai
- group: start
  title: ''
  type: Login
  url: https://customer.infinitusai.com
- group: agent
  href: https://artifacts.apis.io/infinitus/well-known/infinitus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinitus-well-known.yml
- group: agent
  href: https://artifacts.apis.io/infinitus/mcp/infinitus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infinitus-mcp.yml
- group: auth
  href: https://artifacts.apis.io/infinitus/authentication/infinitus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinitus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/infinitus/scopes/infinitus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/infinitus-scopes.yml
- group: design
  href: https://artifacts.apis.io/infinitus/conformance/infinitus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinitus-conformance.yml
- group: design
  href: https://artifacts.apis.io/infinitus/conventions/infinitus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infinitus-conventions.yml
- group: design
  href: https://artifacts.apis.io/infinitus/lifecycle/infinitus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infinitus-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/infinitus/packages/infinitus-packages.yml
  title: ''
  type: Packages
  url: packages/infinitus-packages.yml
- group: commercial
  href: https://artifacts.apis.io/infinitus/plans/infinitus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infinitus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/infinitus/rate-limits/infinitus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infinitus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/infinitus/terms/infinitus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infinitus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infinitus/privacy/infinitus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infinitus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infinitus/compliance/infinitus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/infinitus-compliance.yml
- group: other
  href: https://artifacts.apis.io/infinitus/eligibility/infinitus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infinitus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/infinitus/ai-preferences/infinitus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/infinitus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/infinitus/data-license/infinitus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infinitus-data-license.yml
created: '2026-07-17'
description: 'Infinitus Systems is a safety-first healthcare voice AI platform that automates outbound and inbound phone calls to patients, payors, and providers for clinical and administrative tasks including benefit verification, prior authorization, prescription follow-up, and patient engagement. Its products include AI Agents (autonomous call handling), AI Copilots (human-assisted tools), Studio (a no-code agent builder), and Lens (conversation analysis and real-time clinical risk detection), backed by a healthcare knowledge graph. Benefit verifications are submitted individually or in bulk through the customer portal, CSV upload, or a customer-gated REST and GraphQL API at api.infinitusai.com, with a packaged Salesforce Life Sciences Cloud, Health Cloud, and Agentforce integration. Infinitus operates no public developer portal and publishes no OpenAPI: every API endpoint requires an authenticated customer account. It is SOC 2 Type II certified and signs HIPAA Business Associate Agreements.
  The company is backed by GV and Kleiner Perkins.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/infinitus.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.infinitus.ai over HTTP requiring OAuth.
  name: Infinitus MCP Server
  slug: infinitus-mcp-oauth-server
modified: '2026-10-06'
name: Infinitus
nav: Providers
network: true
overview: 'Infinitus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Voice AI, and Benefit Verification.


  Infinitus'' developer surface includes pricing, engineering blog, support, documentation, authentication, and 27 more developer resources.'
plans:
- name: Infinitus Plans Pricing
  plan_count: 0
  slug: infinitus-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Infinitus Rate Limits
  slug: infinitus-rate-limits
scopes:
- name: Infinitus Scopes
  scope_count: 1
  slug: infinitus-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.3
      facet: regulatory
      mean: 12.1
      score: 34.1
      weight: 0.15
    base: 30.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.04
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 34.0
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infinitus/infinitus-2026-07-25T222407.png
security:
- kind: authentication
  name: Infinitus Authentication
  slug: infinitus-authentication
  summary_line: oauth2/openIdConnect/saml2/http · 0 schemes
- kind: domain-security
  name: Infinitus Domain Security
  slug: infinitus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Infinitus Vulnerability Disclosure
  slug: infinitus-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Infinitus Trust Center
  slug: infinitus-trust-center
  summary_line: SOC 2 Type II, HIPAA Business Associate, CCPA
slug: infinitus
tags:
- Company
- Artificial Intelligence
- Healthcare
- Voice AI
- Benefit Verification
- Prior Authorization
- HIPAA
website: https://www.infinitus.ai
---

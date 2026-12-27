---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: logokit-com Agentic Access
  operation_count: 4
  slug: logokit-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: The LogoKit Logo API allows retrieval of company logos, stock symbols, and brand assets.
  name: Logo API
  slug: logo-api
- baseURL: https://api.logokit.com
  baseurl_source: declared
  description: Operations for retrieving comprehensive brand information
  name: logokit-com Brand API
  phrasing_intents:
  - id: getBrandInfo
    intent: Get company brand information
    question: What address, founding year and employee count does a company have?
  phrasing_ops: 1
  slug: logokit-com-brand-api-api
- baseURL: https://api.logokit.com
  baseurl_source: declared
  description: Operations for retrieving logos by cryptocurrency symbols
  name: logokit-com Crypto Logo API
  phrasing_intents:
  - id: getLogoCrypto
    intent: Get a cryptocurrency logo
    question: Can I get the logo for a cryptocurrency like Bitcoin or Ethereum?
  phrasing_ops: 1
  slug: logokit-com-crypto-logo-api-api
- baseURL: https://api.logokit.com
  baseurl_source: declared
  description: Operations for retrieving company logos by domain
  name: logokit-com Logo API
  phrasing_intents:
  - id: getLogoDomain
    intent: Get a company's logo by domain
    question: How do I get a company's logo from its domain name?
  phrasing_ops: 1
  slug: logokit-com-logo-api-api
- baseURL: https://api.logokit.com
  baseurl_source: declared
  description: Operations for retrieving logos by stock ticker symbols
  name: logokit-com Stock Logo API
  phrasing_intents:
  - id: getLogoTicker
    intent: Get a company's logo from its ticker
    question: How do I get the logo for a company like Apple?
  phrasing_ops: 1
  slug: logokit-com-stock-logo-api-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/logokit-com/capabilities/logokit-com-capability-edges.yml
  title: logokit-com Business Capability Map
  type: CapabilityMap
  url: capabilities/logokit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/logokit-com/agentic-access/logokit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logokit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/logokit-com/plans/logokit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logokit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/logokit-com/rules/logokit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/logokit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/logokit-com/vocabulary/logokit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logokit-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/logokit-com/authentication/logokit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logokit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/logokit-com/errors/logokit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logokit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/logokit-com/conformance/logokit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logokit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logokit-com/llms/logokit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logokit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/logokit-com/a2a/logokit-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/logokit-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/logokit-com/well-known/logokit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logokit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/logokit-com/hosts/logokit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logokit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/logokit-com/vendors/logokit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logokit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logokit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logokit.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.logokit.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/logokit-com/security/logokit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logokit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logokit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.logokit.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.logokit.com/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://logokit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://logokit.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://logokit.com/sign-in
- group: operate
  title: ''
  type: StatusPage
  url: https://status.logokit.com
- group: company
  title: ''
  type: Blog
  url: https://x.com/LogoKitApp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logo-kit
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/logo-kit
- group: commercial
  href: https://artifacts.apis.io/logokit-com/terms/logokit-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/logokit-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/logokit-com/privacy/logokit-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logokit-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/logokit-com/eligibility/logokit-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/logokit-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/logokit-com/data-license/logokit-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/logokit-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.logokit.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.logokit.com/.well-known/skills/index.json
created: '2026-10-30'
description: LogiKit provides a comprehensive Logo API that delivers company logos, stock symbols, and brand assets. It enables developers to integrate brand visuals, retrieve logo images for public companies, and access brand data across various industries. The service includes endpoints for company logos, stock logos, crypto logos, and brand data, supporting use cases in marketing, analytics, and product development. Documentation, pricing, and quick-start guides are available to help users get started quickly.
image: https://cdn.logokit.com/logokit.png
layout: provider
modified: '2026-10-30'
name: logokit-com
nav: Providers
network: true
overview: 'logokit-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Brand API, Crypto Logo API, Logo API, and 2 more. Tagged areas include Company, Logo, Branding, and Data.


  The logokit-com catalog on APIs.io includes 1 Spectral governance ruleset.


  logokit-com''s developer surface includes authentication, API reference, documentation, getting-started guide, pricing, signup flow, engineering blog, and 26 more developer resources.'
plans:
- name: logokit-com Plans Pricing
  plan_count: 7
  slug: logokit-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: logokit-com API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: logokit-com-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 47.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.44
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 47.8
    developer_ergonomics: 50.5
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/logokit-com/logokit-com-2026-11-03T135038.png
security:
- kind: authentication
  name: logokit-com Authentication
  slug: logokit-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: logokit-com Domain Security
  slug: logokit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: logokit-com
tags:
- Company
- Logo
- Branding
- Data
website: https://logokit.com/
---

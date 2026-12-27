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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.fintechstudios.com
  baseurl_source: declared
  description: 'FinTech Studios API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FinTech Studios API
  slug: fintechstudios-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/fintechstudios-com/plans/fintechstudios-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fintechstudios-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fintechstudios-com/rules/fintechstudios-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fintechstudios-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fintechstudios-com/json-ld/fintechstudios-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fintechstudios-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fintechstudios-com/vocabulary/fintechstudios-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fintechstudios-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fintechstudios-com/data-model/fintechstudios-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fintechstudios-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.fintechstudios.com/security
- group: auth
  href: https://artifacts.apis.io/fintechstudios-com/security/fintechstudios-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fintechstudios-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fintechstudios-com/authentication/fintechstudios-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fintechstudios-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fintechstudios-com/conformance/fintechstudios-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fintechstudios-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fintechstudios-com/llms/fintechstudios-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintechstudios-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fintechstudios-com/hosts/fintechstudios-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fintechstudios-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fintechstudios-com/vendors/fintechstudios-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fintechstudios-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fintechstudios.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fintechstudios
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fintechstudios.com/en/latest/lrcm/getting-set-up
- group: auth
  href: https://artifacts.apis.io/fintechstudios-com/security/fintechstudios-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fintechstudios-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fintechstudios-com/security/fintechstudios-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fintechstudios-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fintechstudios-com/security/fintechstudios-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintechstudios-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fintechstudios.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fintechstudios.com/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://www.fintechstudios.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fintechstudios.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.fintechstudios.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fintechstudios.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fintechstudios.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.fintechstudios.com/security
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files.
  evidence:
  - status: 200
    url: https://docs.fintechstudios.com/en/latest/api/vibe-coding/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FinTech Studios builds an AI-powered Intelligence Engine that transforms the world’s information into real‑time, actionable insights. The platform processes millions of documents daily across dozens of languages, delivering personalized news, filings, and data to knowledge workers, developers, and AI agents. Their mission is to democratize access to AI‑driven intelligence for organizations of all sizes, helping users stay ahead of market shifts, regulatory changes, and competitive dynamics.
json_schemas:
- name: GetApiContributorsContributoridSourcesResponse
  property_count: 6
  slug: fintechstudios-com-get-api-contributors-contributorid-sources-response
- name: GetApiRegionsRegionidJurisdictionsResponse
  property_count: 6
  slug: fintechstudios-com-get-api-regions-regionid-jurisdictions-response
- name: GetPhoenixNewsNewidIdIdAngelTaxCredit10Year20MillionExtensio
  property_count: 21
  slug: fintechstudios-com-get-phoenix-news-newid-id-id-angel-tax-credit10-year20-million-extensio
- name: PostAuthLoginResponse
  property_count: 3
  slug: fintechstudios-com-post-auth-login-response
- name: PostGenerativeGenerateRequest
  property_count: 6
  slug: fintechstudios-com-post-generative-generate-request
- name: PutApiDataUploadsIdConfigureRequest
  property_count: 4
  slug: fintechstudios-com-put-api-data-uploads-id-configure-request
jsonld:
- class_count: 26
  name: Fintechstudios Com Context
  property_count: 66
  slug: fintechstudios-com-context
layout: provider
modified: '2026-11-08'
name: FinTech Studios
nav: Providers
network: true
overview: 'FinTech Studios is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Intelligence, Real-Time, News, and Data.


  The FinTech Studios catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FinTech Studios'' developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: FinTech Studios Plans Pricing
  plan_count: 9
  slug: fintechstudios-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: FinTech Studios API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 5
  slug: fintechstudios-com-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 41.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.77
  coverage:
    artifact_dirs: 20
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 46.5
    discoverability: 71.4
    operational_transparency: 14.3
  previous_composite: 43.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FinTech Studios Authentication
  slug: fintechstudios-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FinTech Studios Domain Security
  slug: fintechstudios-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FinTech Studios Vulnerability Disclosure
  slug: fintechstudios-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: FinTech Studios Trust Center
  slug: fintechstudios-com-trust-center
  summary_line: SOC 2, GDPR
slug: fintechstudios-com
tags:
- Artificial Intelligence
- Intelligence
- Real-Time
- News
- Data
website: https://fintechstudios.com/
---

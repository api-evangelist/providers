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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.limy.ai
  baseurl_source: declared
  description: 'Limy AI API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Limy AI API
  slug: limy-ai-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/limy-ai/rules/limy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/limy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/limy-ai/json-ld/limy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/limy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/limy-ai/vocabulary/limy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/limy-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/limy-ai/data-model/limy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/limy-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/limy-ai/changelog/limy-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/limy-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/limy-ai/authentication/limy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limy-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/limy-ai/conformance/limy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/limy-ai/llms/limy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/limy-ai/well-known/limy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/limy-ai/hosts/limy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/limy-ai/vendors/limy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limy-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://support.limy.ai/trust-center
- group: operate
  title: ''
  type: Support
  url: https://support.limy.ai/
- group: start
  title: ''
  type: Login
  url: https://app.limy.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://limy.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://limy.ai/blog
- group: auth
  href: https://artifacts.apis.io/limy-ai/security/limy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getlimy.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://limy.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://limy.ai/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getlimy.ai/
coverage:
  checked: '2026-11-17'
  detail: GraphQL endpoint https://api.limy.ai/graphql returns 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.limy.ai/graphql
  - status: 401
    url: https://api.limy.ai/mcp
  reason: auth-required
  state: gated
created: '2026-11-17'
description: Limy AI provides a platform that enables brands to operate in the agent era, leveraging AI assistants to influence customer decisions and actions from discovery to purchase. Their services include competitive intelligence, AI traffic monitoring, ad analytics, and comprehensive AI-driven marketing solutions, helping enterprises capture and convert AI-driven traffic effectively.
image: https://framerusercontent.com/images/M9KIbotjxGRkU13vZ3hC2Z0g67k.jpg
json_schemas:
- name: GetV1PromptsPromptidRawResponsesResponse
  property_count: 3
  slug: limy-ai-get-v1-prompts-promptid-raw-responses-response
- name: GetV1PromptsRawResponsesAvailableResponse
  property_count: 2
  slug: limy-ai-get-v1-prompts-raw-responses-available-response
- name: PostV1AuthAccesskeyExchangeResponse
  property_count: 2
  slug: limy-ai-post-v1-auth-accesskey-exchange-response
jsonld:
- class_count: 3
  name: Limy Ai Context
  property_count: 7
  slug: limy-ai-context
layout: provider
modified: '2026-11-17'
name: Limy AI
nav: Providers
network: true
overview: 'Limy AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Analytics, Competitive Intelligence, and Platform.


  The Limy AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Limy AI''s developer surface includes changelog, authentication, support, engineering blog, documentation, and 17 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Limy AI API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: limy-ai-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 33.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limy-ai/limy-ai-2026-12-08T224741.png
security:
- kind: authentication
  name: Limy AI Authentication
  slug: limy-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Limy AI Domain Security
  slug: limy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: limy-ai
tags:
- Artificial Intelligence
- Marketing
- Analytics
- Competitive Intelligence
- Platform
website: https://limy.ai/
---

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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Slideless HTTP API providing endpoints for creating and managing presentation decks.
  name: Slideless API
  slug: slideless-api
- baseURL: https://europe-west1-slideless-ai.cloudfunctions.net
  baseurl_source: declared
  description: 'Slideless API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Slideless API
  slug: slideless-ai-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/slideless-ai/rules/slideless-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/slideless-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/slideless-ai/json-ld/slideless-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slideless-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/slideless-ai/vocabulary/slideless-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slideless-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slideless-ai/data-model/slideless-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slideless-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/slideless-ai/authentication/slideless-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slideless-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/slideless-ai/conformance/slideless-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slideless-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slideless-ai/llms/slideless-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slideless-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/slideless-ai/a2a/slideless-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/slideless-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/slideless-ai/well-known/slideless-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slideless-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/slideless-ai/hosts/slideless-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slideless-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/slideless-ai/vendors/slideless-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slideless-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/slideless-ai/packages/slideless-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/slideless-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/slideless-ai/packages/slideless-ai-packages.yml
  title: ''
  type: Packages
  url: packages/slideless-ai-packages.yml
- group: start
  title: ''
  type: Login
  url: https://app.slideless.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slideless-ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.slideless.ai\
- group: auth
  href: https://artifacts.apis.io/slideless-ai/security/slideless-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slideless-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slideless.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.slideless.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.slideless.ai/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.slideless.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.slideless.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slideless.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slideless.ai/terms
coverage:
  checked: '2026-11-25'
  detail: Documentation provides a base URL but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.slideless.ai/api-reference/overview.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Slideless AI provides a platform that transforms AI-generated text responses into shareable, presentation‑style decks. Users can push content from agents like Claude, ChatGPT, or custom tools to Slideless, which creates a public URL with version history, tracking, and collaboration features. The service supports API keys, CLI tools, and integrates with various AI models, enabling teams to share research, proposals, and updates as interactive presentations rather than raw text.
image: https://slideless.ai/og-image.png
json_schemas:
- name: GetVerifyapikeyResponse
  property_count: 2
  slug: slideless-ai-get-verifyapikey-response
- name: PostClicompleteloginRequest
  property_count: 4
  slug: slideless-ai-post-clicompletelogin-request
- name: PostClicompleteloginResponse
  property_count: 11
  slug: slideless-ai-post-clicompletelogin-response
- name: PostClicompletesignupRequest
  property_count: 14
  slug: slideless-ai-post-clicompletesignup-request
- name: PostClicompletesignupResponse
  property_count: 12
  slug: slideless-ai-post-clicompletesignup-response
- name: PostClirequestsignupotpResponse
  property_count: 2
  slug: slideless-ai-post-clirequestsignupotp-response
jsonld:
- class_count: 29
  name: Slideless Ai Context
  property_count: 44
  slug: slideless-ai-context
layout: provider
modified: '2026-11-24'
name: Slideless
nav: Providers
network: true
overview: 'Slideless is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Presentation, and Collaboration.


  The Slideless catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slideless'' developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Slideless API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: slideless-ai-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 33.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.35
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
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
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Slideless Authentication
  slug: slideless-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Slideless Domain Security
  slug: slideless-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slideless-ai
tags:
- Company
- Artificial Intelligence
- Presentation
- Collaboration
website: https://slideless.ai/
---

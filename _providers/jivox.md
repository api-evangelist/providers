---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DaVinci Commerce API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: DaVinci Commerce API
  slug: jivox-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/jivox/rules/jivox-rules.yml
  title: ''
  type: Spectral
  url: rules/jivox-rules.yml
- group: design
  href: https://artifacts.apis.io/jivox/json-ld/jivox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jivox-context.jsonld
- group: design
  href: https://artifacts.apis.io/jivox/vocabulary/jivox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jivox-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jivox/data-model/jivox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jivox-data-model.yml
- group: design
  href: https://artifacts.apis.io/jivox/conventions/jivox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jivox-conventions.yml
- group: design
  href: https://artifacts.apis.io/jivox/conformance/jivox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jivox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jivox/llms/jivox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jivox-llms.txt
- group: other
  href: https://artifacts.apis.io/jivox/hosts/jivox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jivox-hosts.yml
- group: other
  href: https://artifacts.apis.io/jivox/vendors/jivox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jivox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://davincicommerce.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://davincicommerce.ai/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://davincicommerce.ai/press/
- group: company
  title: ''
  type: Blog
  url: https://davincicommerce.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.davincicommerce.ai/davinci-commerce-api-documentation/account-setup
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.davincicommerce.ai/
- group: auth
  href: https://artifacts.apis.io/jivox/security/jivox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jivox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://davincicommerce.ai/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL files were found on the provider's documented sites.
  evidence:
  - status: 200
    url: https://davincicommerce.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: DaVinci Commerce, formerly Jivox, provides an AI‑native platform that automates and personalizes commerce‑media advertising campaigns. It unites creative, audience and media workflows, enabling brands and retailers to launch personalized, compliant campaigns in minutes. Trusted by major consumer brands, the platform leverages generative and agentic AI to boost sales across digital, social, video and in‑store channels.
image: https://davincicommerce.ai/wp-content/uploads/2026/10/ai-assistants-and-agents-logos-1.webp
json_schemas:
- name: GetV2AccountsAccountidMediaPlansMediaplanidResponse
  property_count: 3
  slug: jivox-get-v2-accounts-accountid-media-plans-mediaplanid-response
- name: GetV2AccountsAccountidMediaPlansMediaplanidTagsCreatetagsidR
  property_count: 3
  slug: jivox-get-v2-accounts-accountid-media-plans-mediaplanid-tags-createtagsid-r
- name: GetV2AdServersResponse
  property_count: 3
  slug: jivox-get-v2-ad-servers-response
- name: PostV2AccountsAccountidMediaPlansRequest
  property_count: 4
  slug: jivox-post-v2-accounts-accountid-media-plans-request
- name: PutV2AccountsAccountidMediaPlansMediaplanidRequest
  property_count: 4
  slug: jivox-put-v2-accounts-accountid-media-plans-mediaplanid-request
- name: PutV2AccountsAccountidMediaPlansMediaplanidResponse
  property_count: 7
  slug: jivox-put-v2-accounts-accountid-media-plans-mediaplanid-response
jsonld:
- class_count: 14
  name: Jivox Context
  property_count: 22
  slug: jivox-context
layout: provider
modified: '2026-12-04'
name: DaVinci Commerce
nav: Providers
network: true
overview: 'DaVinci Commerce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Commerce, Advertising, Personalization, and Platform.


  The DaVinci Commerce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DaVinci Commerce''s developer surface includes engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: DaVinci Commerce API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: jivox-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jivox/jivox-2026-12-08T221851.png
security:
- kind: domain-security
  name: DaVinci Commerce Domain Security
  slug: jivox-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jivox
tags:
- Artificial Intelligence
- Commerce
- Advertising
- Personalization
- Platform
website: https://davincicommerce.ai/
---

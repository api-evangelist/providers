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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at the developer portal, but no machine‑readable contract was found.
  name: Melius API
  slug: melius-api-2
- baseURL: https://api.melius.com
  baseurl_source: declared
  description: Melius API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Melius API
  slug: melius-api
artifact_total: 14
asyncapis:
- description: ''
  name: Melius Webhooks
  slug: melius-webhooks
common:
- group: design
  href: https://artifacts.apis.io/melius/rules/melius-rules.yml
  title: ''
  type: Spectral
  url: rules/melius-rules.yml
- group: design
  href: https://artifacts.apis.io/melius/json-ld/melius-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/melius-context.jsonld
- group: design
  href: https://artifacts.apis.io/melius/vocabulary/melius-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/melius-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/melius/asyncapi/melius-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/melius-webhooks.yml
- group: design
  href: https://artifacts.apis.io/melius/data-model/melius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/melius-data-model.yml
- group: build
  href: https://artifacts.apis.io/melius/cli/melius-cli.yml
  title: ''
  type: CLI
  url: cli/melius-cli.yml
- group: design
  href: https://artifacts.apis.io/melius/conventions/melius-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/melius-conventions.yml
- group: design
  href: https://artifacts.apis.io/melius/conventions/melius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/melius-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.melius.com/
- group: auth
  href: https://artifacts.apis.io/melius/authentication/melius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/melius-authentication.yml
- group: design
  href: https://artifacts.apis.io/melius/conformance/melius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/melius-conformance.yml
- group: agent
  href: https://artifacts.apis.io/melius/llms/melius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/melius-llms.txt
- group: other
  href: https://artifacts.apis.io/melius/a2a/melius-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/melius-a2a.yml
- group: agent
  href: https://artifacts.apis.io/melius/well-known/melius-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/melius-well-known.yml
- group: other
  href: https://artifacts.apis.io/melius/hosts/melius-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/melius-hosts.yml
- group: other
  href: https://artifacts.apis.io/melius/vendors/melius-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/melius-vendors.yml
- group: build
  href: https://artifacts.apis.io/melius/packages/melius-packages.yml
  title: ''
  type: SDKs
  url: packages/melius-packages.yml
- group: build
  href: https://artifacts.apis.io/melius/packages/melius-packages.yml
  title: ''
  type: Packages
  url: packages/melius-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.melius.com/
- group: start
  title: ''
  type: Sandbox
  url: https://www.melius.com/product/playground
- group: start
  title: ''
  type: Login
  url: https://app.melius.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.melius.com/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.melius.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/melius/security/melius-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/melius-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/melius/security/melius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/melius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.melius.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.melius.com/
- group: company
  title: ''
  type: Blog
  url: https://www.melius.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.melius.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.melius.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.melius.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.melius.com/contact
coverage:
  checked: '2026-12-22'
  detail: Documentation is publicly accessible but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://docs.melius.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Melius is an AI‑native operating system for creatives, offering a suite of generative tools for video, image, and content creation. The platform enables teams to produce campaigns, product mockups, and marketing assets at scale, with AI agents that assist in design, editing, and workflow automation. Melius provides a cloud‑based solution for brands, agencies, and creators to streamline creative production, integrate with existing tools, and accelerate time‑to‑market for visual content.
image: https://www.melius.com/opengraph-image.png?opengraph-image.0lq7zy1trfffe.png
json_schemas:
- name: PostCastVideosPrepareRequest
  property_count: 14
  slug: melius-post-cast-videos-prepare-request
- name: PostCastVideosPrepareResponse
  property_count: 8
  slug: melius-post-cast-videos-prepare-response
- name: PostDittoRequest
  property_count: 10
  slug: melius-post-ditto-request
- name: PostTeamsTeamidCustomAvatarRendersQuoteRequest
  property_count: 5
  slug: melius-post-teams-teamid-custom-avatar-renders-quote-request
- name: PostTeamsTeamidCustomAvatarRendersRequest
  property_count: 5
  slug: melius-post-teams-teamid-custom-avatar-renders-request
- name: PostTeamsTeamidCustomAvatarsRequest
  property_count: 5
  slug: melius-post-teams-teamid-custom-avatars-request
jsonld:
- class_count: 47
  name: Melius Context
  property_count: 78
  slug: melius-context
layout: provider
modified: '2026-12-21'
name: Melius
nav: Providers
network: true
overview: 'Melius is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Creative, Marketing, and Platform.


  The Melius catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Melius'' developer surface includes CLI, authentication, sandbox, getting-started guide, API reference, documentation, engineering blog, and 25 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Melius API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: melius-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 44.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 69.8
    discoverability: 64.3
    operational_transparency: 21.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Melius Authentication
  slug: melius-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Melius Domain Security
  slug: melius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Melius Trust Center
  slug: melius-trust-center
  summary_line: SOC 2
slug: melius
tags:
- Company
- Artificial Intelligence
- Creative
- Marketing
- Platform
website: https://www.melius.com/
---

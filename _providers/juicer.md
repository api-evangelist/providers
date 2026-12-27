---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Social media aggregation API providing endpoints to fetch feeds, manage channels, and publish content.
  name: Juicer API
  slug: juicer-api-2
- baseURL: https://api.juicer.io
  baseurl_source: declared
  description: Juicer.io API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Juicer.io API
  slug: juicer-api
artifact_total: 15
asyncapis:
- description: ''
  name: Juicer Webhooks
  slug: juicer-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/juicer/plans/juicer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juicer-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/juicer/rules/juicer-rules.yml
  title: ''
  type: Spectral
  url: rules/juicer-rules.yml
- group: design
  href: https://artifacts.apis.io/juicer/json-ld/juicer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/juicer-context.jsonld
- group: design
  href: https://artifacts.apis.io/juicer/vocabulary/juicer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/juicer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/juicer/asyncapi/juicer-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/juicer-webhooks.yml
- group: design
  href: https://artifacts.apis.io/juicer/data-model/juicer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/juicer-data-model.yml
- group: design
  href: https://artifacts.apis.io/juicer/conventions/juicer-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/juicer-conventions.yml
- group: design
  href: https://artifacts.apis.io/juicer/conventions/juicer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/juicer-conventions.yml
- group: auth
  href: https://artifacts.apis.io/juicer/security/juicer-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/juicer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/juicer/authentication/juicer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juicer-authentication.yml
- group: design
  href: https://artifacts.apis.io/juicer/conformance/juicer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juicer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/juicer/llms/juicer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juicer-llms.txt
- group: other
  href: https://artifacts.apis.io/juicer/a2a/juicer-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/juicer-a2a.yml
- group: auth
  href: https://artifacts.apis.io/juicer/well-known/juicer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/juicer-security.txt
- group: auth
  href: https://artifacts.apis.io/juicer/well-known/juicer-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/juicer-help-security.txt
- group: auth
  href: https://artifacts.apis.io/juicer/well-known/juicer-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/juicer-app-security.txt
- group: auth
  href: https://artifacts.apis.io/juicer/well-known/juicer-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/juicer-api-security.txt
- group: agent
  href: https://artifacts.apis.io/juicer/well-known/juicer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juicer-well-known.yml
- group: other
  href: https://artifacts.apis.io/juicer/hosts/juicer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juicer-hosts.yml
- group: other
  href: https://artifacts.apis.io/juicer/vendors/juicer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/juicer-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juicer.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.juicer.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juicer.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.juicer.io/pricing
- group: start
  title: ''
  type: Login
  url: https://www.juicer.io/log-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/juicer-io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.juicer.io/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.juicer.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.juicer.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.juicer.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.juicer.io/api-reference/quickstart/get-an-api-key-with-an-email-no-dashboard-no-prior-signup
- group: auth
  href: https://artifacts.apis.io/juicer/security/juicer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/juicer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/juicer/security/juicer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juicer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.juicer.io/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juicer-io/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://juicer.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.juicer.io/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-05'
  detail: Developers site provides HTML/Markdown docs but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 410
    url: https://api.juicer.io/openapi.json
  - status: 404
    url: https://developers.juicer.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Juicer.io provides a social media aggregation platform that lets businesses embed real‑time feeds from Instagram, Facebook, LinkedIn, Twitter, TikTok, YouTube and many other networks onto their websites. Users can customize layouts, filter content, moderate posts, and add call‑to‑actions, enabling brands to boost engagement, showcase testimonials, and streamline content management without manual updates.
image: https://www.juicer.io/marketing/shared/524b3b35_og-juicer-dbcebc133625f76c24585682965b99a88be880aee8cf1faaae21a5439fbbd04e.png
json_schemas:
- name: GetDataPostsResponse
  property_count: 2
  slug: juicer-get-data-posts-response
- name: GetFeedsFeedidEmbedResponse
  property_count: 5
  slug: juicer-get-feeds-feedid-embed-response
- name: GetV1FeedsFeedidSourcesResponse
  property_count: 2
  slug: juicer-get-v1-feeds-feedid-sources-response
- name: PatchV1PublishingPostsIdRequest
  property_count: 1
  slug: juicer-patch-v1-publishing-posts-id-request
- name: PostSocialAccountsConnectUrlRequest
  property_count: 1
  slug: juicer-post-social-accounts-connect-url-request
- name: PostV1PublishingPostsRequest
  property_count: 1
  slug: juicer-post-v1-publishing-posts-request
jsonld:
- class_count: 8
  name: Juicer Context
  property_count: 13
  slug: juicer-context
layout: provider
modified: '2026-12-04'
name: Juicer.io
nav: Providers
network: true
overview: 'Juicer.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Aggregation, Embeddings, and Marketing.


  The Juicer.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Juicer.io''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, API reference, and 30 more developer resources.'
plans:
- name: Juicer.io Plans Pricing
  plan_count: 9
  slug: juicer-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Juicer.io API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 1
  slug: juicer-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 46.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 62.1
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juicer/juicer-2026-12-08T222057.png
security:
- kind: authentication
  name: Juicer.io Authentication
  slug: juicer-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Juicer.io Domain Security
  slug: juicer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Juicer.io Vulnerability Disclosure
  slug: juicer-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: juicer
tags:
- Social Media
- Aggregation
- Embeddings
- Marketing
website: https://www.juicer.io/
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: derived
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
    pagination_ratio: false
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
  score: 28.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Connect an AI assistant
  name: WyvStudio API
  slug: wyvstudio-api
- baseURL: https://app.wyvstudio.com
  baseurl_source: declared
  description: WyvStudio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: WyvStudio API
  slug: wyvstudio-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/wyvstudio-com/capabilities/wyvstudio-com-capability-edges.yml
  title: WyvStudio Business Capability Map
  type: CapabilityMap
  url: capabilities/wyvstudio-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wyvstudio-com/plans/wyvstudio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wyvstudio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wyvstudio-com/rules/wyvstudio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wyvstudio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wyvstudio-com/json-ld/wyvstudio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wyvstudio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wyvstudio-com/vocabulary/wyvstudio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wyvstudio-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wyvstudio-com/data-model/wyvstudio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wyvstudio-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wyvstudio-com/changelog/wyvstudio-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wyvstudio-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/wyvstudio-com/conventions/wyvstudio-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wyvstudio-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/wyvstudio-com/conventions/wyvstudio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wyvstudio-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/wyvstudio-com/conformance/wyvstudio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wyvstudio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wyvstudio-com/llms/wyvstudio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wyvstudio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wyvstudio-com/well-known/wyvstudio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wyvstudio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wyvstudio-com/hosts/wyvstudio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wyvstudio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wyvstudio-com/vendors/wyvstudio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wyvstudio-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://wyvstudio.com/help
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wyvstudio.com/category/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://wyvstudio.com/changelog
- group: auth
  href: https://artifacts.apis.io/wyvstudio-com/security/wyvstudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wyvstudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wyvstudio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wyvstudio.com/api-and-connectors/connect-an-ai-assistant
- group: start
  title: ''
  type: SignUp
  url: https://app.wyvstudio.com/register?free=1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wyvstudio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wyvstudio.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://wyvstudio.com/
coverage:
  checked: '2026-11-29'
  detail: Documentation page is a JavaScript‑rendered Docusaurus site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.wyvstudio.com/api-and-connectors/connect-an-ai-assistant/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WyvStudio provides short, AI‑generated ad and social videos for lean marketing teams. Users can input ideas, scripts, or product links, and the platform creates under‑minute videos with customizable presenters, voice‑overs, and graphics. Plans are transparent with credit‑based pricing, and all created content is owned by the customer. The service includes a free first video, a 14‑day money‑back guarantee, and options for creators, agencies, and enterprises.
image: https://s3.us-east-005.backblazeb2.com/frame-cast/marketing/og/og-default-v1.jpg
json_schemas:
- name: PostApiDeveloperV1QuotesResponse
  property_count: 1
  slug: wyvstudio-com-post-api-developer-v1-quotes-response
- name: PostApiDeveloperV1VideosResponse
  property_count: 1
  slug: wyvstudio-com-post-api-developer-v1-videos-response
- name: PostCharactersRequest
  property_count: 3
  slug: wyvstudio-com-post-characters-request
- name: PostQuotesRequest
  property_count: 5
  slug: wyvstudio-com-post-quotes-request
- name: PostVideosIdAssistantPlansRequest
  property_count: 3
  slug: wyvstudio-com-post-videos-id-assistant-plans-request
- name: PostVideosIdPostsRequest
  property_count: 11
  slug: wyvstudio-com-post-videos-id-posts-request
jsonld:
- class_count: 34
  name: Wyvstudio Com Context
  property_count: 29
  slug: wyvstudio-com-context
layout: provider
modified: '2026-11-28'
name: WyvStudio
nav: Providers
network: true
overview: 'WyvStudio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Marketing, Artificial Intelligence, Advertising, and Software-as-a-Service.


  The WyvStudio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WyvStudio''s developer surface includes changelog, support, getting-started guide, documentation, signup flow, pricing, and 18 more developer resources.'
plans:
- name: WyvStudio Plans Pricing
  plan_count: 9
  slug: wyvstudio-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: WyvStudio API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: wyvstudio-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 33.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WyvStudio Domain Security
  slug: wyvstudio-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wyvstudio-com
tags:
- Video
- Marketing
- Artificial Intelligence
- Advertising
- Software-as-a-Service
- Company
website: https://wyvstudio.com/
---

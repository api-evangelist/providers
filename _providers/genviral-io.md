---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for posting, scheduling, slideshows, Studio AI, analytics, and automation across your platform.
  name: Genviral Partner API
  slug: genviral-partner-api
- baseURL: https://www.genviral.io
  baseurl_source: declared
  description: 'genviral-io API as documented publicly: 36 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: genviral-io API
  slug: genviral-io-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/genviral-io/vendors/genviral-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genviral-io-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/genviral-io/plans/genviral-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genviral-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/genviral-io/rules/genviral-io-rules.yml
  title: ''
  type: Spectral
  url: rules/genviral-io-rules.yml
- group: design
  href: https://artifacts.apis.io/genviral-io/json-ld/genviral-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genviral-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/genviral-io/vocabulary/genviral-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genviral-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/genviral-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/genviral-io/data-model/genviral-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genviral-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/genviral-io/conformance/genviral-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genviral-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genviral-io/llms/genviral-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genviral-io-llms.txt
- group: other
  href: https://artifacts.apis.io/genviral-io/a2a/genviral-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/genviral-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/genviral-io/well-known/genviral-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genviral-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/genviral-io/hosts/genviral-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genviral-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genviral.io/terms
- group: auth
  title: ''
  type: Security
  url: https://www.genviral.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genviral.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.genviral.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.genviral.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.genviral.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genviral.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.genviral.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/genviral-io/security/genviral-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/genviral-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/genviral-io/security/genviral-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genviral-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genviral.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.genviral.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.genviral.io/.well-known/skills/index.json
coverage:
  checked: '2026-11-09'
  detail: Docs are provided as markdown but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://docs.genviral.io/api-reference/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Genviral offers an AI‑driven social media scheduler and content creation platform that generates, schedules, and publishes posts across up to ten platforms for businesses. The service includes an AI studio for creating images and videos, hosted accounts that run on real devices, and programmatic access via REST API, CLI, and agent skills. It also provides unified analytics and competitor tracking for managed accounts.
image: https://www.genviral.io/og.jpg
json_schemas:
- name: GetApiPartnerV1Posts11111111111111111111111111111111Response
  property_count: 11
  slug: genviral-io-get-api-partner-v1-posts11111111111111111111111111111111-response
- name: PostPacksPackidImagesResponse
  property_count: 8
  slug: genviral-io-post-packs-packid-images-response
- name: PostPacksResponse
  property_count: 8
  slug: genviral-io-post-packs-response
- name: PostPostsPostidCommitResponse
  property_count: 8
  slug: genviral-io-post-posts-postid-commit-response
- name: PostPostsPrepareResponse
  property_count: 8
  slug: genviral-io-post-posts-prepare-response
- name: PostPostsResponse
  property_count: 8
  slug: genviral-io-post-posts-response
jsonld:
- class_count: 18
  name: Genviral Io Context
  property_count: 26
  slug: genviral-io-context
layout: provider
modified: '2026-11-09'
name: genviral-io
nav: Providers
network: true
overview: 'genviral-io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Scheduling, AI Content Generation, Hosted Accounts, Analytics, and Multi-Platform Publishing.


  The genviral-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  genviral-io''s developer surface includes pricing, changelog, engineering blog, documentation, API reference, and 20 more developer resources.'
plans:
- name: genviral-io Plans Pricing
  plan_count: 4
  slug: genviral-io-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: genviral-io API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: genviral-io-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 35.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.32
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 24.9
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genviral-io/genviral-io-2026-12-08T211749.png
security:
- kind: domain-security
  name: genviral-io Domain Security
  slug: genviral-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: genviral-io Vulnerability Disclosure
  slug: genviral-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: genviral-io
tags:
- Social Media Scheduling
- AI Content Generation
- Hosted Accounts
- Analytics
- Multi-Platform Publishing
website: https://genviral.io/
---

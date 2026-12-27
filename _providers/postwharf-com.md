---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for PostWharf social media publishing platform.
  name: PostWharf API
  slug: postwharf-api
- baseURL: https://api.postwharf.com
  baseurl_source: declared
  description: 'PostWharf API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PostWharf API
  slug: postwharf-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Postwharf Com Webhooks
  slug: postwharf-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/postwharf-com/rate-limits/postwharf-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postwharf-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postwharf-com/plans/postwharf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postwharf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postwharf-com/rules/postwharf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/postwharf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/postwharf-com/json-ld/postwharf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postwharf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/postwharf-com/vocabulary/postwharf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postwharf-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postwharf-com/asyncapi/postwharf-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postwharf-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/postwharf-com/data-model/postwharf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postwharf-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/postwharf-com/cli/postwharf-com-cli.yml
  title: ''
  type: CLI
  url: cli/postwharf-com-cli.yml
- group: design
  href: https://artifacts.apis.io/postwharf-com/conventions/postwharf-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postwharf-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postwharf-com/authentication/postwharf-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postwharf-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/postwharf-com/conformance/postwharf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postwharf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postwharf-com/llms/postwharf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postwharf-com-llms.txt
- group: other
  href: https://artifacts.apis.io/postwharf-com/hosts/postwharf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postwharf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postwharf-com/vendors/postwharf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postwharf-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/postwharf-com/packages/postwharf-com-packages.yml
  title: ''
  type: SDKs
  url: packages/postwharf-com-packages.yml
- group: build
  href: https://artifacts.apis.io/postwharf-com/packages/postwharf-com-packages.yml
  title: ''
  type: Packages
  url: packages/postwharf-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postwharf.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postwharf.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://postwharf.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://postwharf.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://postwharf.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://postwharf.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://postwharf.com/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://postwharf.com/blog/facebook-business-manager-setup-and-checks
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.postwharf.com</code
- group: auth
  href: https://artifacts.apis.io/postwharf-com/security/postwharf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postwharf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postwharf.com/
coverage:
  checked: '2026-11-21'
  detail: API reference page provides HTML docs but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://postwharf.com/docs/api/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PostWharf is a social media publishing tool that lets users connect multiple accounts, schedule and publish posts across platforms from a single composer. It offers a REST API, CLI, and AI connector, charging per workspace rather than per channel. Operated by Eternum Capital FZE LLC in the UAE with servers in Manchester, UK. The service emphasizes reliability, queue‑based delivery, and detailed receipt tracking for each post.
image: https://postwharf.com/assets/og.png?v=8c68a2b8
json_schemas:
- name: GetV1PostsIdResponse
  property_count: 4
  slug: postwharf-com-get-v1-posts-id-response
- name: PatchV1PostsIdRequest
  property_count: 7
  slug: postwharf-com-patch-v1-posts-id-request
- name: PostV1AuthSignupRequest
  property_count: 4
  slug: postwharf-com-post-v1-auth-signup-request
- name: PostV1ChannelsRequest
  property_count: 4
  slug: postwharf-com-post-v1-channels-request
- name: PostV1MediaRequest
  property_count: 3
  slug: postwharf-com-post-v1-media-request
- name: PostV1MediaUploadUrlRequest
  property_count: 3
  slug: postwharf-com-post-v1-media-upload-url-request
jsonld:
- class_count: 15
  name: Postwharf Com Context
  property_count: 26
  slug: postwharf-com-context
layout: provider
modified: '2026-11-21'
name: PostWharf
nav: Providers
network: true
overview: 'PostWharf is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Publishing, Automation, and Software-as-a-Service.


  The PostWharf catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PostWharf''s developer surface includes CLI, authentication, pricing, documentation, changelog, engineering blog, API reference, and 20 more developer resources.'
plans:
- name: PostWharf Plans Pricing
  plan_count: 4
  slug: postwharf-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: PostWharf Rate Limits
  slug: postwharf-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PostWharf API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: postwharf-com-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 44.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.32
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 62.8
    discoverability: 55.4
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PostWharf Authentication
  slug: postwharf-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PostWharf Domain Security
  slug: postwharf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postwharf-com
tags:
- Social Media
- Publishing
- Automation
- Software-as-a-Service
website: https://postwharf.com/
---

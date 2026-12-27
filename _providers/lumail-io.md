---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Lumail Agentic Access
  operation_count: 28
  slug: lumail-io-agentic-access
  summary_line: 28 operations · 18 acting
api_count: 1
apis:
- baseURL: https://lumail.io
  baseurl_source: declared
  description: Draft and scheduled campaigns.
  name: Lumail Campaigns API
  slug: lumail-io-campaigns-api
- baseURL: https://lumail.io
  baseurl_source: declared
  description: Sending domain registration and DNS.
  name: Lumail Domains API
  slug: lumail-io-domains-api
- baseURL: https://lumail.io
  baseurl_source: declared
  description: Transactional email.
  name: Lumail Email API
  slug: lumail-io-email-api
- baseURL: https://lumail.io
  baseurl_source: declared
  description: Subscriber activity events.
  name: Lumail Events API
  slug: lumail-io-events-api
- baseURL: https://lumail.io
  baseurl_source: declared
  description: Subscriber records and tags.
  name: Lumail Subscribers API
  slug: lumail-io-subscribers-api
- baseURL: https://lumail.io
  baseurl_source: declared
  description: Organization audience tags.
  name: Lumail Tags API
  slug: lumail-io-tags-api
- baseURL: https://lumail.io
  baseurl_source: declared
  description: Address verification service.
  name: Lumail Verify API
  slug: lumail-io-verify-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/lumail-io/capabilities/lumail-io-capability-edges.yml
  title: Lumail Business Capability Map
  type: CapabilityMap
  url: capabilities/lumail-io-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumail.io/legal/terms
- group: agent
  href: https://artifacts.apis.io/lumail-io/agentic-access/lumail-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumail-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lumail-io/rate-limits/lumail-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lumail-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lumail-io/plans/lumail-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumail-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumail-io/rules/lumail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lumail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lumail-io/json-ld/lumail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumail-io/vocabulary/lumail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumail-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumail-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumail-io/data-model/lumail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumail-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/lumail-io/cli/lumail-io-cli.yml
  title: ''
  type: CLI
  url: cli/lumail-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/lumail-io/changelog/lumail-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lumail-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/lumail-io/authentication/lumail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumail-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/lumail-io/lifecycle/lumail-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lumail-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lumail-io/lifecycle/lumail-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lumail-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lumail-io/errors/lumail-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumail-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumail-io/conformance/lumail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumail-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumail-io/llms/lumail-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumail-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lumail-io/well-known/lumail-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumail-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumail-io/hosts/lumail-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumail-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumail-io/vendors/lumail-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumail-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/lumail-io/packages/lumail-io-packages.yml
  title: ''
  type: SDKs
  url: packages/lumail-io-packages.yml
- group: build
  href: https://artifacts.apis.io/lumail-io/packages/lumail-io-packages.yml
  title: ''
  type: Packages
  url: packages/lumail-io-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://lumail.io/support
- group: start
  title: ''
  type: Login
  url: https://lumail.io/auth/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://lumail.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://lumail.io/docs/workflows/workflow-getting-started
- group: auth
  href: https://artifacts.apis.io/lumail-io/security/lumail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumail.io/
- group: docs
  title: ''
  type: Documentation
  url: https://lumail.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://lumail.io/docs/api-reference/v2
- group: commercial
  title: ''
  type: Pricing
  url: https://lumail.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://lumail.io/posts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumail.io/privacy
created: '2026-11-17'
description: Lumail provides AI-powered email marketing tools that help businesses create, personalize, and automate email campaigns. The platform offers features such as AI-generated copy, segmentation, workflow automation, and analytics, aiming to simplify email marketing and improve engagement. Lumail targets marketers, SaaS founders, and content creators looking for smarter email solutions, and positions itself as an alternative to traditional platforms like Mailchimp and Brevo.
image: https://lumail.io/opengraph-image
json_schemas:
- name: CampaignListResponse
  property_count: 6
  slug: lumail-io-campaign-list-response
- name: SubscriberInput
  property_count: 11
  slug: lumail-io-subscriber-input
- name: TransactionalEmailInput
  property_count: 8
  slug: lumail-io-transactional-email-input
- name: V2EmailObject
  property_count: 10
  slug: lumail-io-v2-email-object
- name: V2TransactionalEmailInput
  property_count: 13
  slug: lumail-io-v2-transactional-email-input
- name: VerifyResponse
  property_count: 12
  slug: lumail-io-verify-response
jsonld:
- class_count: 35
  name: Lumail Io Context
  property_count: 78
  slug: lumail-io-context
layout: provider
modified: '2026-11-17'
name: Lumail
nav: Providers
network: true
overview: 'Lumail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Campaigns API, Domains API, Email API, and 4 more. Tagged areas include Company, Artificial Intelligence, Email Marketing, Automation, and Software-as-a-Service.


  The Lumail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lumail''s developer surface includes CLI, changelog, authentication, support, getting-started guide, documentation, API reference, and 27 more developer resources.'
plans:
- name: Lumail Plans Pricing
  plan_count: 4
  slug: lumail-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Lumail Rate Limits
  slug: lumail-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Lumail API Rules
  rule_count: 75
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 6
  slug: lumail-io-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.49
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/lumail-io/lumail-io-2026-12-08T225523.png
security:
- kind: authentication
  name: Lumail Authentication
  slug: lumail-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lumail Domain Security
  slug: lumail-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: lumail-io-campaign-send
  slug: lumail-io-campaign-send
  url: https://artifacts.apis.io/lumail-io/skills/lumail-io-campaign-send.md
- name: lumail-io-manage-tags
  slug: lumail-io-manage-tags
  url: https://artifacts.apis.io/lumail-io/skills/lumail-io-manage-tags.md
- name: lumail-io-upsert-subscriber
  slug: lumail-io-upsert-subscriber
  url: https://artifacts.apis.io/lumail-io/skills/lumail-io-upsert-subscriber.md
slug: lumail-io
tags:
- Company
- Artificial Intelligence
- Email Marketing
- Automation
- Software-as-a-Service
website: https://lumail.io/
---

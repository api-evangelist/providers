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
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Кто звонил? Agentic Access
  operation_count: 13
  slug: ktozvonil-net-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- baseURL: https://ktozvonil.net/api/v2
  baseurl_source: declared
  description: The auth API from Кто звонил? — 2 operation(s) for auth.
  name: Кто звонил? Auth API
  slug: ktozvonil-net-auth-api
- baseURL: https://ktozvonil.net/api/v2
  baseurl_source: declared
  description: The feed API from Кто звонил? — 4 operation(s) for feed.
  name: Кто звонил? Feed API
  slug: ktozvonil-net-feed-api
- baseURL: https://ktozvonil.net/api/v2
  baseurl_source: declared
  description: The numbers API from Кто звонил? — 3 operation(s) for numbers.
  name: Кто звонил? Numbers API
  slug: ktozvonil-net-numbers-api
- baseURL: https://ktozvonil.net/api/v2
  baseurl_source: declared
  description: The reviews API from Кто звонил? — 1 operation(s) for reviews.
  name: Кто звонил? Reviews API
  slug: ktozvonil-net-reviews-api
- baseURL: https://ktozvonil.net/api/v2
  baseurl_source: declared
  description: The user API from Кто звонил? — 3 operation(s) for user.
  name: Кто звонил? User API
  slug: ktozvonil-net-user-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/ktozvonil-net/agentic-access/ktozvonil-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ktozvonil-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ktozvonil-net/rules/ktozvonil-net-rules.yml
  title: ''
  type: Spectral
  url: rules/ktozvonil-net-rules.yml
- group: design
  href: https://artifacts.apis.io/ktozvonil-net/json-ld/ktozvonil-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ktozvonil-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/ktozvonil-net/vocabulary/ktozvonil-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ktozvonil-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ktozvonil-net/data-model/ktozvonil-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ktozvonil-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/ktozvonil-net/errors/ktozvonil-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ktozvonil-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ktozvonil-net/conformance/ktozvonil-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ktozvonil-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ktozvonil-net/llms/ktozvonil-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ktozvonil-net-llms.txt
- group: other
  href: https://artifacts.apis.io/ktozvonil-net/a2a/ktozvonil-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ktozvonil-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ktozvonil-net/well-known/ktozvonil-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ktozvonil-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/ktozvonil-net/hosts/ktozvonil-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ktozvonil-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/ktozvonil-net/vendors/ktozvonil-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ktozvonil-net-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://ktozvonil.net/login
- group: company
  title: ''
  type: Blog
  url: https://ktozvonil.net/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ktozvonil
- group: auth
  href: https://artifacts.apis.io/ktozvonil-net/authentication/ktozvonil-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ktozvonil-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ktozvonil-net/security/ktozvonil-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ktozvonil-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ktozvonil.net/
- group: docs
  title: ''
  type: Documentation
  url: https://ktozvonil.net/catalog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ktozvonil.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ktozvonil.net/rules
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ktozvonil.net/.well-known/agent-skills/index.json
created: '2026-11-14'
description: Кто звонил? – сервис, позволяющий пользователям проверять входящие телефонные звонки, определять их происхождение (спам, мошенники, коллекторы или полезные звонки) на основе отзывов сообщества. Пользователи могут вводить номер телефона и получать вердикт, а также рекомендации о дальнейших действиях. Платформа собирает более 2,2 млн номеров и более 240k отзывов, обновляемых еженедельно, предоставляя актуальную информацию о потенциальных угрозах.
image: https://ktozvonil.net/static/img/main.png
json_schemas:
- name: Bootstrap
  property_count: 2
  slug: ktozvonil-net-bootstrap
- name: CommentPage
  property_count: 2
  slug: ktozvonil-net-comment-page
- name: HotItem
  property_count: 3
  slug: ktozvonil-net-hot-item
- name: NumberPayload
  property_count: 8
  slug: ktozvonil-net-number-payload
- name: ReviewRequest
  property_count: 5
  slug: ktozvonil-net-review-request
- name: ReviewSubmitResult
  property_count: 3
  slug: ktozvonil-net-review-submit-result
jsonld:
- class_count: 13
  name: Ktozvonil Net Context
  property_count: 36
  slug: ktozvonil-net-context
layout: provider
modified: '2026-11-14'
name: Кто звонил?
nav: Providers
network: true
overview: 'Кто звонил? publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Feed API, Numbers API, and 2 more. Tagged areas include Telecommunications, Spam Detection, Community Reviews, Russian, and Phone Number Lookup.


  The Кто звонил? catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Кто звонил?''s developer surface includes engineering blog, authentication, documentation, and 19 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Кто звонил? API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: ktozvonil-net-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 20.4
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.02
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ktozvonil-net/ktozvonil-net-2026-12-08T223523.png
security:
- kind: authentication
  name: Кто звонил? Authentication
  slug: ktozvonil-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Кто звонил? Domain Security
  slug: ktozvonil-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ktozvonil-net
tags:
- Telecommunications
- Spam Detection
- Community Reviews
- Russian
- Phone Number Lookup
website: https://ktozvonil.net/
---

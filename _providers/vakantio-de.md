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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Vakantio Agentic Access
  operation_count: 18
  slug: vakantio-de-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The Auth API from Vakantio, for auth.
  name: Vakantio Auth API
  slug: vakantio-de-auth-api
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The Blog API from Vakantio, for blog.
  name: Vakantio Blog API
  slug: vakantio-de-blog-api
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The Destination API from Vakantio, for destination.
  name: Vakantio Destination API
  slug: vakantio-de-destination-api
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The Destinations API from Vakantio, for destinations.
  name: Vakantio Destinations API
  slug: vakantio-de-destinations-api
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The Like Post API from Vakantio, for like post.
  name: Vakantio Like Post API
  slug: vakantio-de-like-post-api
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The Mcp API from Vakantio, for mcp.
  name: Vakantio MCP API
  slug: vakantio-de-mcp-api
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The Posts API from Vakantio, for posts.
  name: Vakantio Posts API
  slug: vakantio-de-posts-api
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The Search API from Vakantio, for search.
  name: Vakantio Search API
  slug: vakantio-de-search-api
- baseURL: https://api.vakantio.de
  baseurl_source: declared
  description: The User API from Vakantio, for user.
  name: Vakantio User API
  slug: vakantio-de-user-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/vakantio-de/capabilities/vakantio-de-capability-edges.yml
  title: Vakantio Business Capability Map
  type: CapabilityMap
  url: capabilities/vakantio-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vakantio-de/agentic-access/vakantio-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vakantio-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vakantio-de/rules/vakantio-de-rules.yml
  title: ''
  type: Spectral
  url: rules/vakantio-de-rules.yml
- group: design
  href: https://artifacts.apis.io/vakantio-de/json-ld/vakantio-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vakantio-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/vakantio-de/vocabulary/vakantio-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vakantio-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vakantio-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vakantio-de/data-model/vakantio-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vakantio-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/vakantio-de/errors/vakantio-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vakantio-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vakantio-de/conformance/vakantio-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vakantio-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vakantio-de/llms/vakantio-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vakantio-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/vakantio-de/well-known/vakantio-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vakantio-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/vakantio-de/hosts/vakantio-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vakantio-de-hosts.yml
- group: build
  href: https://artifacts.apis.io/vakantio-de/packages/vakantio-de-packages.yml
  title: ''
  type: SDKs
  url: packages/vakantio-de-packages.yml
- group: build
  href: https://artifacts.apis.io/vakantio-de/packages/vakantio-de-packages.yml
  title: ''
  type: Packages
  url: packages/vakantio-de-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://vakantio.de/de/signup
- group: company
  title: ''
  type: Blog
  url: https://vakantio.de/de/blog/jandm-today
- group: auth
  href: https://artifacts.apis.io/vakantio-de/scopes/vakantio-de-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vakantio-de-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vakantio-de/authentication/vakantio-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vakantio-de-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vakantio-de/security/vakantio-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vakantio-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vakantio.de/
- group: company
  title: ''
  type: About
  url: https://vakantio.de/ueber-vakantio
- group: other
  title: ''
  type: Imprint
  url: https://vakantio.de/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vakantio.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vakantio.de/nutzungsbedingungen
- group: commercial
  title: ''
  type: Pricing
  url: https://vakantio.de/de/premium
created: '2026-11-27'
description: Vakantio is a travel‑blog network platform that lets travelers create personal blogs, share photos, videos and interactive maps of their trips. Users can follow, comment on, and be inspired by journeys from over 180 countries, with options for private or public sharing and premium features for unlimited content.
image: https://vakantio.de/client-assets/images/favicon/android-icon-192x192.png
json_schemas:
- name: PostSummary
  property_count: 12
  slug: vakantio-de-post-summary
jsonld:
- class_count: 2
  name: Vakantio De Context
  property_count: 15
  slug: vakantio-de-context
layout: provider
modified: '2026-11-27'
name: Vakantio
nav: Providers
network: true
overview: 'Vakantio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Blog API, Destination API, and 6 more. Tagged areas include Company.


  The Vakantio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vakantio''s developer surface includes signup flow, engineering blog, authentication, pricing, and 21 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Vakantio API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: vakantio-de-rules
scopes:
- name: Vakantio Scopes
  scope_count: 1
  slug: vakantio-de-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 39.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.9
  coverage:
    artifact_dirs: 25
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 22.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Vakantio Authentication
  slug: vakantio-de-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Vakantio Domain Security
  slug: vakantio-de-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search
  slug: vakantio-de-search
  url: https://artifacts.apis.io/vakantio-de/skills/vakantio-de-search.md
slug: vakantio-de
tags:
- Company
website: https://vakantio.de/
---

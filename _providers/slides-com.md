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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Slides Agentic Access
  operation_count: 21
  slug: slides-com-agentic-access
  summary_line: 21 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.slides.com
  baseurl_source: declared
  description: The Account API from Slides — 1 operation(s) for account.
  name: Slides Account API
  slug: slides-com-account-api
- baseURL: https://api.slides.com
  baseurl_source: declared
  description: The Browse decks API from Slides — 3 operation(s) for browse decks.
  name: Slides Browse decks API
  slug: slides-com-browse-decks-api
- baseURL: https://api.slides.com
  baseurl_source: declared
  description: The Exports API from Slides — 2 operation(s) for exports.
  name: Slides Exports API
  slug: slides-com-exports-api
- baseURL: https://api.slides.com
  baseurl_source: declared
  description: The Manage decks API from Slides — 4 operation(s) for manage decks.
  name: Slides Manage decks API
  slug: slides-com-manage-decks-api
- baseURL: https://api.slides.com
  baseurl_source: declared
  description: The Sharing API from Slides — 2 operation(s) for sharing.
  name: Slides Sharing API
  slug: slides-com-sharing-api
- baseURL: https://api.slides.com
  baseurl_source: declared
  description: The Slides API from Slides — 3 operation(s) for slides.
  name: Slides Slides API
  slug: slides-com-slides-api
- baseURL: https://api.slides.com
  baseurl_source: declared
  description: The Team API from Slides — 2 operation(s) for team.
  name: Slides Team API
  slug: slides-com-team-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/slides-com/capabilities/slides-com-capability-edges.yml
  title: Slides Business Capability Map
  type: CapabilityMap
  url: capabilities/slides-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/slides-com/agentic-access/slides-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slides-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/slides-com/rules/slides-com-rules.yml
  title: ''
  type: Spectral
  url: rules/slides-com-rules.yml
- group: design
  href: https://artifacts.apis.io/slides-com/json-ld/slides-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slides-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/slides-com/vocabulary/slides-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slides-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/slides-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slides-com/data-model/slides-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slides-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/slides-com/changelog/slides-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slides-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/slides-com/security/slides-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/slides-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/slides-com/errors/slides-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slides-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slides-com/conformance/slides-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slides-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slides-com/llms/slides-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slides-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/slides-com/well-known/slides-com-ws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slides-com-ws-security.txt
- group: auth
  href: https://artifacts.apis.io/slides-com/well-known/slides-com-webservices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slides-com-webservices-security.txt
- group: auth
  href: https://artifacts.apis.io/slides-com/well-known/slides-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slides-com-security.txt
- group: auth
  href: https://artifacts.apis.io/slides-com/well-known/slides-com-devportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slides-com-devportal-security.txt
- group: auth
  href: https://artifacts.apis.io/slides-com/well-known/slides-com-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slides-com-apidocs-security.txt
- group: auth
  href: https://artifacts.apis.io/slides-com/well-known/slides-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slides-com-api-security.txt
- group: auth
  href: https://artifacts.apis.io/slides-com/well-known/slides-com-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slides-com-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/slides-com/well-known/slides-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slides-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slides-com/hosts/slides-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slides-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://slides.com/docs/categories/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.slides.com</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slides
- group: auth
  href: https://artifacts.apis.io/slides-com/scopes/slides-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/slides-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/slides-com/authentication/slides-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slides-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slides-com/security/slides-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slides-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slides-com/security/slides-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slides-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slides.com/
- group: docs
  title: ''
  type: Documentation
  url: https://slides.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://slides.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://slides.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slides.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slides.com/privacy?root=true
created: '2026-11-24'
description: Slides is a professional presentation platform that enables users to create, collaborate on, and share slide decks with AI assistance. It offers a range of templates, design tools, and features for teams, including real‑time collaboration, AI‑powered content generation, analytics, and integration with tools like Claude and ChatGPT. Users can present live, embed decks, export to various formats, and host presentations securely. The service targets individuals, teams, and enterprises seeking polished, customizable presentations with modern workflow capabilities.
image: https://static.slid.es/logo/v3/slides-symbol.png
json_schemas:
- name: ApiResponse
  property_count: 2
  slug: slides-com-api-response
jsonld:
- class_count: 2
  name: Slides Com Context
  property_count: 3
  slug: slides-com-context
layout: provider
modified: '2026-11-24'
name: Slides
nav: Providers
network: true
overview: 'Slides publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Browse decks API, Exports API, and 4 more. Tagged areas include Presentation, Collaboration, Artificial Intelligence, Software-as-a-Service, and Slides.


  The Slides catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slides'' developer surface includes changelog, getting-started guide, authentication, documentation, API reference, pricing, and 28 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Slides API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: slides-com-rules
scopes:
- name: Slides Scopes
  scope_count: 2
  slug: slides-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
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
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Slides Authentication
  slug: slides-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Slides Domain Security
  slug: slides-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Slides Vulnerability Disclosure
  slug: slides-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: slides-com-create-and-retrieve-slide
  slug: slides-com-create-and-retrieve-slide
  url: https://artifacts.apis.io/slides-com/skills/slides-com-create-and-retrieve-slide.md
- name: slides-com-export-deck
  slug: slides-com-export-deck
  url: https://artifacts.apis.io/slides-com/skills/slides-com-export-deck.md
- name: slides-com-manage-deck-sharing
  slug: slides-com-manage-deck-sharing
  url: https://artifacts.apis.io/slides-com/skills/slides-com-manage-deck-sharing.md
slug: slides-com
tags:
- Presentation
- Collaboration
- Artificial Intelligence
- Software-as-a-Service
- Slides
website: https://slides.com/
---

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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: FeedNest Agentic Access
  operation_count: 35
  slug: feednest-com-agentic-access
  summary_line: 35 operations · 16 acting
api_count: 1
apis:
- description: FeedNest Public API provides access to feeds, articles, highlights, notes, and more.
  name: FeedNest Public API
  slug: feednest-public-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: AI-powered features
  name: FeedNest AI API
  slug: feednest-com-ai-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Newsfeed article operations
  name: FeedNest Articles API
  slug: feednest-com-articles-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: RSS feed subscriptions
  name: FeedNest Feeds API
  slug: feednest-com-feeds-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Feed folder organization
  name: FeedNest Folders API
  slug: feednest-com-folders-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Service health checks
  name: FeedNest Health API
  slug: feednest-com-health-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Article highlight management
  name: FeedNest Highlights API
  slug: feednest-com-highlights-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Article note management
  name: FeedNest Notes API
  slug: feednest-com-notes-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Public RSS output feeds
  name: FeedNest Output Feeds API
  slug: feednest-com-output-feeds-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Saved/bookmarked articles
  name: FeedNest Saved API
  slug: feednest-com-saved-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Reading statistics
  name: FeedNest Stats API
  slug: feednest-com-stats-api
- baseURL: https://feednest.com
  baseurl_source: declared
  description: Tag management and article tagging
  name: FeedNest Tags API
  slug: feednest-com-tags-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/feednest-com/capabilities/feednest-com-capability-edges.yml
  title: FeedNest Business Capability Map
  type: CapabilityMap
  url: capabilities/feednest-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/feednest-com/agentic-access/feednest-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/feednest-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/feednest-com/plans/feednest-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feednest-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feednest-com/rules/feednest-com-rules.yml
  title: ''
  type: Spectral
  url: rules/feednest-com-rules.yml
- group: design
  href: https://artifacts.apis.io/feednest-com/json-ld/feednest-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feednest-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/feednest-com/vocabulary/feednest-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feednest-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/feednest-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/feednest-com/data-model/feednest-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feednest-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/feednest-com/changelog/feednest-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/feednest-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.feednest.com/security-policy
- group: auth
  href: https://artifacts.apis.io/feednest-com/authentication/feednest-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feednest-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/feednest-com/errors/feednest-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/feednest-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/feednest-com/conformance/feednest-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feednest-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feednest-com/llms/feednest-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feednest-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/feednest-com/well-known/feednest-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/feednest-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/feednest-com/well-known/feednest-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/feednest-com-security.txt
- group: auth
  href: https://artifacts.apis.io/feednest-com/well-known/feednest-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/feednest-com-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/feednest-com/well-known/feednest-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feednest-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/feednest-com/hosts/feednest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feednest-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/feednest-com/vendors/feednest-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feednest-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.feednest.com/auth/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.feednest.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.feednest.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/feednest-com/security/feednest-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/feednest-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/feednest-com/security/feednest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feednest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.feednest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.feednest.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.feednest.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.feednest.com/
- group: operate
  title: ''
  type: Support
  url: https://www.feednest.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feednest.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feednest.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://feednest.com/openapi.json
  - status: null
    url: https://www.feednest.com/openapi.json
  - status: 401
    url: https://www.feednest.com/api/mcp
  - status: 200
    url: https://feednest.com/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: FeedNest is an AI‑powered news aggregation platform that helps focused minds and strategic leaders consume trusted information without distraction. It offers privacy‑first reading, conversational interaction via Claude or ChatGPT, and integrates RSS feeds with intelligent summarization to streamline knowledge management and research.
image: https://www.feednest.com/og/feednest-2026-10.png
jsonld:
- class_count: 11
  name: Feednest Com Context
  property_count: 43
  slug: feednest-com-context
layout: provider
modified: '2026-11-07'
name: FeedNest
nav: Providers
network: true
overview: 'FeedNest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including AI API, Articles API, Feeds API, and 9 more. Tagged areas include Artificial Intelligence, News, Aggregation, Privacy, and Productivity.


  The FeedNest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FeedNest''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, and 26 more developer resources.'
plans:
- name: FeedNest Plans Pricing
  plan_count: 4
  slug: feednest-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: FeedNest API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 7
  slug: feednest-com-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 52.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: FeedNest Authentication
  slug: feednest-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FeedNest Domain Security
  slug: feednest-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FeedNest Vulnerability Disclosure
  slug: feednest-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: feednest-com-article-note-management
  slug: feednest-com-article-note-management
  url: https://artifacts.apis.io/feednest-com/skills/feednest-com-article-note-management.md
- name: feednest-com-manage-highlights
  slug: feednest-com-manage-highlights
  url: https://artifacts.apis.io/feednest-com/skills/feednest-com-manage-highlights.md
- name: feednest-com-mark-article-read
  slug: feednest-com-mark-article-read
  url: https://artifacts.apis.io/feednest-com/skills/feednest-com-mark-article-read.md
- name: feednest-com-save-article
  slug: feednest-com-save-article
  url: https://artifacts.apis.io/feednest-com/skills/feednest-com-save-article.md
slug: feednest-com
tags:
- Artificial Intelligence
- News
- Aggregation
- Privacy
- Productivity
- Company
website: https://www.feednest.com/
---

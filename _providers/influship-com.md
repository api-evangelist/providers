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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Influship Agentic Access
  operation_count: 42
  slug: influship-com-agentic-access
  summary_line: 42 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.influship.com
  baseurl_source: declared
  description: Look up known creator email addresses by creator ID or social username. Empty or unresolved results are not billable.
  name: Influship Creator Emails API
  slug: influship-com-creator-emails-api
- baseURL: https://api.influship.com
  baseurl_source: declared
  description: Retrieve creator profiles and discover new creators through search, autocomplete, and lookalike matching. Creators are cross-platform entities that may have profiles on multiple social networks.
  name: Influship Creators API
  slug: influship-com-creators-api
- baseURL: https://api.influship.com
  baseurl_source: declared
  description: Research Instagram, TikTok, and YouTube profiles, content, metrics, and transcripts with live platform endpoints.
  name: Influship Live Scraping API
  slug: influship-com-live-scraping-api
- baseURL: https://api.influship.com
  baseurl_source: declared
  description: Retrieve and analyze social media posts with engagement metrics, media content, and performance data.
  name: Influship Posts API
  slug: influship-com-posts-api
- baseURL: https://api.influship.com
  baseurl_source: declared
  description: Access individual social media profiles with detailed metrics, growth data, and activity information. Profiles are platform-specific accounts linked to creators.
  name: Influship Profiles API
  slug: influship-com-profiles-api
- baseURL: https://api.influship.com
  baseurl_source: declared
  description: The Ready API from Influship — 1 operation(s) for ready.
  name: Influship Ready API
  slug: influship-com-ready-api
- baseURL: https://api.influship.com
  baseurl_source: declared
  description: AI-powered semantic search to find creators using natural language queries. Understands intent and context to match creators based on content themes, audience, and style.
  name: Influship Search API
  slug: influship-com-search-api
- baseURL: https://api.influship.com
  baseurl_source: declared
  description: Private creator shortlists saved to your API account or OAuth user.
  name: Influship Shortlists API
  slug: influship-com-shortlists-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/influship-com/capabilities/influship-com-capability-edges.yml
  title: Influship Business Capability Map
  type: CapabilityMap
  url: capabilities/influship-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/influship-com/agentic-access/influship-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/influship-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/influship-com/rate-limits/influship-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/influship-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/influship-com/plans/influship-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/influship-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/influship-com/rules/influship-com-rules.yml
  title: ''
  type: Spectral
  url: rules/influship-com-rules.yml
- group: design
  href: https://artifacts.apis.io/influship-com/json-ld/influship-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/influship-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/influship-com/vocabulary/influship-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/influship-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/influship-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/influship-com/data-model/influship-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/influship-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/influship-com/changelog/influship-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/influship-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/influship-com/conventions/influship-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/influship-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/influship-com/authentication/influship-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/influship-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/influship-com/errors/influship-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/influship-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/influship-com/conformance/influship-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/influship-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/influship-com/llms/influship-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/influship-com-llms.txt
- group: other
  href: https://artifacts.apis.io/influship-com/a2a/influship-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/influship-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/influship-com/well-known/influship-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/influship-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/influship-com/hosts/influship-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/influship-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/influship-com/vendors/influship-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/influship-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/influship-com/packages/influship-com-packages.yml
  title: ''
  type: SDKs
  url: packages/influship-com-packages.yml
- group: build
  href: https://artifacts.apis.io/influship-com/packages/influship-com-packages.yml
  title: ''
  type: Packages
  url: packages/influship-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.influship.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.influship.com/status/default
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.influship.com/tools/extension/privacy
- group: start
  title: ''
  type: Login
  url: https://app.influship.com/auth/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://www.influship.com/team/annison-van
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.influship.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Influship
- group: auth
  href: https://artifacts.apis.io/influship-com/security/influship-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influship-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.influship.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.influship.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.influship.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.influship.com/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.influship.com/developers/ai-agents
- group: company
  title: ''
  type: Blog
  url: https://www.influship.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.influship.com/pricing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/influship/influship-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.influship.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.influship.com/.well-known/skills/index.json
created: '2026-11-12'
description: Influship is an AI-powered creator search platform that helps brands discover and evaluate influencers. It analyzes content, audiences, and brand fit across over 10 million profiles, offering free starter access and detailed insights for marketing campaigns. The service aims to streamline influencer marketing by providing data-driven recommendations and performance metrics.
image: https://www.influship.com/images/og-default.png
json_schemas:
- name: IngestCreatorRequest
  property_count: 3
  slug: influship-com-ingest-creator-request
- name: LiveProfileResponse
  property_count: 1
  slug: influship-com-live-profile-response
- name: LookalikeRequest
  property_count: 4
  slug: influship-com-lookalike-request
- name: ReadinessResponse
  property_count: 3
  slug: influship-com-readiness-response
- name: SearchRequest
  property_count: 5
  slug: influship-com-search-request
- name: SearchResponse
  property_count: 6
  slug: influship-com-search-response
jsonld:
- class_count: 120
  name: Influship Com Context
  property_count: 199
  slug: influship-com-context
layout: provider
modified: '2026-11-12'
name: Influship
nav: Providers
network: true
overview: 'Influship publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Creator Emails API, Creators API, Live Scraping API, and 5 more. Tagged areas include Artificial Intelligence, Influencer Marketing, Creator Search, Data Analytics, and Marketing.


  The Influship catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Influship''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Influship Plans Pricing
  plan_count: 2
  slug: influship-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Influship Rate Limits
  slug: influship-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Influship API Rules
  rule_count: 70
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 14
  slug: influship-com-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.62
  coverage:
    artifact_dirs: 30
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 59.9
    discoverability: 85.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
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
    score: 0.0
screenshot: https://apis.io/screenshots/influship-com/influship-com-2026-12-08T220508.png
security:
- kind: authentication
  name: Influship Authentication
  slug: influship-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Influship Domain Security
  slug: influship-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: influship-com-get-instagram-post-with-transcript
  slug: influship-com-get-instagram-post-with-transcript
  url: https://artifacts.apis.io/influship-com/skills/influship-com-get-instagram-post-with-transcript.md
- name: influship-com-ingest-and-retrieve-creator
  slug: influship-com-ingest-and-retrieve-creator
  url: https://artifacts.apis.io/influship-com/skills/influship-com-ingest-and-retrieve-creator.md
- name: influship-com-manage-shortlists
  slug: influship-com-manage-shortlists
  url: https://artifacts.apis.io/influship-com/skills/influship-com-manage-shortlists.md
- name: influship-com-search-workflow
  slug: influship-com-search-workflow
  url: https://artifacts.apis.io/influship-com/skills/influship-com-search-workflow.md
slug: influship-com
tags:
- Artificial Intelligence
- Influencer Marketing
- Creator Search
- Data Analytics
- Marketing
website: https://www.influship.com/
---

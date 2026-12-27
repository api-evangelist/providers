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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public Hasura GraphQL API for the VoyceMe platform — 332 queries, 21 public insert mutations, and 493 subscriptions across the voyce_ (comics platform), storypack_/storytech_ (AI characters), and blog
  name: VoyceMe GraphQL API
  slug: voyceme-graphql-api
artifact_total: 5
common:
- group: docs
  href: https://artifacts.apis.io/voyceme/graphql/voyceme-graphql.graphql
  title: ''
  type: GraphQL
  url: graphql/voyceme-graphql.graphql
- group: auth
  href: https://artifacts.apis.io/voyceme/authentication/voyceme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voyceme-authentication.yml
- group: design
  href: https://artifacts.apis.io/voyceme/conventions/voyceme-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voyceme-conventions.yml
- group: design
  href: https://artifacts.apis.io/voyceme/errors/voyceme-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voyceme-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voyceme/conformance/voyceme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voyceme-conformance.yml
- group: design
  href: https://artifacts.apis.io/voyceme/data-model/voyceme-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voyceme-data-model.yml
- group: agent
  href: https://artifacts.apis.io/voyceme/mcp/voyceme-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/voyceme-mcp.yml
- group: agent
  href: https://artifacts.apis.io/voyceme/llms/voyceme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyceme-llms.txt
- group: agent
  href: https://artifacts.apis.io/voyceme/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/voyceme/security/voyceme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyceme-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://playengine.voyce.me/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://playengine.voyce.me/developers/
- group: start
  title: ''
  type: Portal
  url: https://creators.voyce.me/
- group: company
  title: ''
  type: Blog
  url: https://www.voyce.me/blog
- group: operate
  title: ''
  type: Support
  url: https://www.voyce.me/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voyce.me/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voyce.me/pages/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://voyce.me
- group: commercial
  href: https://artifacts.apis.io/voyceme/terms/voyceme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voyceme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voyceme/privacy/voyceme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voyceme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voyceme/eligibility/voyceme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voyceme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voyceme/ai-preferences/voyceme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voyceme-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/voyceme/data-license/voyceme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voyceme-data-license.yml
created: '2026-07-17'
description: VoyceMe (voyce.me) is a North American manga, webtoon, and web-novel creator platform where independent creators publish serialized comics and novels and readers discover, follow, comment on, and support them, with a merch shop and an engaged creator community. The company also runs an AI-character product line — Play Engine and its "storypack"/"storytech" surfaces — for world-model-grounded playable characters. VoyceMe operates a public, unauthenticated Hasura GraphQL API (graphql.voyce.me) exposing its catalog of series, chapters, panels, users, engagement, editorial blog content, and AI chatbots. Backed by 500 Global and Redpoint Ventures.
image: https://www.voyce.me/favicon.ico
layout: provider
modified: '2026-07-21'
name: VoyceMe
nav: Providers
network: true
overview: 'VoyceMe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manga, Webtoons, Web Novels, and Comics.


  VoyceMe''s developer surface includes authentication, documentation, developer portal, engineering blog, support, and 18 more developer resources.'
random_paper: 0
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    base: 32.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.2
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voyceme/voyceme-2026-09-02T170317.png
security:
- kind: authentication
  name: VoyceMe Authentication
  slug: voyceme-authentication
  summary_line: none/http · 3 schemes
- kind: domain-security
  name: VoyceMe Domain Security
  slug: voyceme-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Explore VoyceMe AI characters
  slug: voyceme-ai-characters
  url: https://artifacts.apis.io/voyceme/skills/voyceme-ai-characters.md
- name: Browse the VoyceMe catalog
  slug: voyceme-browse-catalog
  url: https://artifacts.apis.io/voyceme/skills/voyceme-browse-catalog.md
slug: voyceme
tags:
- Company
- Manga
- Webtoons
- Web Novels
- Comics
- Publishing
- Creators
- GraphQL
- AI Characters
- Entertainment
- Media
website: https://voyce.me
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Matter Agentic Access
  operation_count: 17
  slug: matter-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.getmatter.com/public/v1
  baseurl_source: declared
  description: Your user profile and API quota.
  name: Matter Account API
  phrasing_intents:
  - id: getMe
    intent: Get my Matter account and quota
    question: Which Matter account am I signed in as?
  phrasing_ops: 1
  slug: matter-account-api
- baseURL: https://api.getmatter.com/public/v1
  baseurl_source: declared
  description: Highlights and notes on items.
  name: Matter Annotations API
  phrasing_intents:
  - id: listAnnotations
    intent: List annotations on a library item
    question: What annotations exist on a Matter library item?
  - id: getAnnotation
    intent: Get one annotation
    question: How do I read a single annotation?
  - id: updateAnnotation
    intent: Set or clear an annotation's note
    question: How do I add a note to an annotation?
  - id: deleteAnnotation
    intent: Delete an annotation
    question: How do I permanently remove an annotation?
  phrasing_ops: 4
  slug: matter-annotations-api
- baseURL: https://api.getmatter.com/public/v1
  baseurl_source: declared
  description: Articles, podcasts, videos, PDFs, and tweets in your library.
  name: Matter Items API
  phrasing_intents:
  - id: listItems
    intent: List library items
    question: Which items are in my Matter library?
  - id: createItem
    intent: Save a URL to the library
    question: How do I save a webpage to my library?
  - id: getItem
    intent: Get an item's full details
    question: What metadata is stored for one saved item?
  - id: updateItem
    intent: Update an item's status, favorite or progress
    question: Can I mark an item as read or favorite?
  - id: deleteItem
    intent: Delete an item from the library
    question: How do I permanently remove an item?
  phrasing_ops: 5
  slug: matter-items-api
- baseURL: https://api.getmatter.com/public/v1
  baseurl_source: declared
  description: Reading time history.
  name: Matter Reading Sessions API
  phrasing_intents:
  - id: listReadingSessions
    intent: List my reading sessions
    question: How long have I been reading each day this week?
  phrasing_ops: 1
  slug: matter-reading-sessions-api
- baseURL: https://api.getmatter.com/public/v1
  baseurl_source: declared
  description: Full-text search across Matter.
  name: Matter Search API
  phrasing_intents:
  - id: search
    intent: Search my Matter library by keyword
    question: How do I search my Matter library for a specific phrase?
  phrasing_ops: 1
  slug: matter-search-api
- baseURL: https://api.getmatter.com/public/v1
  baseurl_source: declared
  description: Labels for organizing items.
  name: Matter Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags in the library
    question: What tags exist in my Matter library?
  - id: updateTag
    intent: Rename a tag
    question: Can I rename a tag so every item with it gets the new name?
  - id: deleteTag
    intent: Delete a tag and its items
    question: How do I permanently remove a tag and all items that carry it?
  - id: addTagToItem
    intent: Add a tag to an item
    question: How do I tag an item with a new tag name?
  - id: removeTagFromItem
    intent: Remove a tag from an item
    question: How do I take a tag off an item without deleting the tag?
  phrasing_ops: 5
  slug: matter-tags-api
artifact_total: 21
collections:
- collection_type: open
  name: Matter Account API
  slug: open-matter-account-api
- collection_type: open
  name: Matter Account Annotations API
  slug: open-matter-annotations-api
- collection_type: open
  name: Matter Account Items API
  slug: open-matter-items-api
- collection_type: open
  name: Matter Account Reading Sessions API
  slug: open-matter-reading-sessions-api
- collection_type: open
  name: Matter Account Search API
  slug: open-matter-search-api
- collection_type: open
  name: Matter Account Tags API
  slug: open-matter-tags-api
common:
- group: other
  href: https://artifacts.apis.io/matter/overlays/matter-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/matter-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getmatter.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getmatter.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getmatter.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getmatter.com/api/quickstart
- group: auth
  href: https://artifacts.apis.io/matter/authentication/matter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matter-authentication.yml
- group: design
  href: https://artifacts.apis.io/matter/conventions/matter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matter-conventions.yml
- group: design
  href: https://artifacts.apis.io/matter/errors/matter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/matter-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/matter/rate-limits/matter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matter-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/matter/lifecycle/matter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/matter-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/matter/lifecycle/matter-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/matter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/matter/data-model/matter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/matter-data-model.yml
- group: design
  href: https://artifacts.apis.io/matter/conformance/matter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matter-conformance.yml
- group: build
  href: https://artifacts.apis.io/matter/packages/matter-packages.yml
  title: ''
  type: Packages
  url: packages/matter-packages.yml
- group: build
  href: https://artifacts.apis.io/matter/cli/matter-cli.yml
  title: ''
  type: CLI
  url: cli/matter-cli.yml
- group: agent
  href: https://artifacts.apis.io/matter/mcp/matter-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/matter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/matter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/matter/agentic-access/matter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/matter-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/matter/llms/matter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matter-llms.txt
- group: agent
  href: https://artifacts.apis.io/matter/well-known/matter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matter-well-known.yml
- group: auth
  href: https://artifacts.apis.io/matter/well-known/matter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/matter-security.txt
- group: auth
  href: https://artifacts.apis.io/matter/security/matter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/matter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/matter/security/matter-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/matter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/matter/security/matter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matter-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getmatterapp
- group: operate
  title: ''
  type: Support
  url: mailto:hello@getmatter.com
- group: start
  title: ''
  type: SignUp
  url: https://web.getmatter.com
- group: start
  title: ''
  type: Login
  url: https://web.getmatter.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmatter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmatter.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.getmatter.com
- group: commercial
  href: https://artifacts.apis.io/matter/terms/matter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matter/privacy/matter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matter/eligibility/matter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matter-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/matter/data-license/matter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/matter-data-license.yml
created: '2026-07-17'
description: Matter is a modern read-later application for people who take reading seriously — save articles, newsletters, podcasts, PDFs, and tweets from anywhere and read them in a clean, focused interface on iOS and the web, with highlighting, notes, tags, offline search, text-to-speech, and audio transcription of podcasts and videos. For Matter Pro subscribers, Matter ships a public REST API (api.getmatter.com/public/v1) to save, organize, search, and incrementally sync a reading library, secured with a personal Bearer token. It is complemented by a first-party CLI/TUI and official Obsidian, Roam, and Logseq highlight-export integrations. Matter is backed by GV (Google Ventures).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/matter.png
layout: provider
modified: '2026-07-20'
name: Matter
nav: Providers
network: true
overview: 'Matter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Annotations API, Items API, and 3 more. Tagged areas include Company, Consumer, Reading, Read Later, and Productivity.


  The Matter catalog on APIs.io includes 1 Spectral governance ruleset.


  Matter''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, support, signup flow, and 28 more developer resources.'
random_paper: 13
rate_limits:
- limit_count: 6
  name: Matter Rate Limits
  slug: matter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Matter API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: matter-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.73
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 71.9
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/matter/matter-2026-07-25T230422.png
security:
- kind: authentication
  name: Matter Authentication
  slug: matter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Matter Domain Security
  slug: matter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Matter Vulnerability Disclosure
  slug: matter-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Save and organize an article in Matter
  slug: matter-save-and-organize
  url: https://artifacts.apis.io/matter/skills/matter-save-and-organize.md
- name: Search Matter and read an item with its highlights
  slug: matter-search-and-read
  url: https://artifacts.apis.io/matter/skills/matter-search-and-read.md
- name: Incrementally sync a Matter library
  slug: matter-sync-library
  url: https://artifacts.apis.io/matter/skills/matter-sync-library.md
slug: matter
tags:
- Company
- Consumer
- Reading
- Read Later
- Productivity
- Content
- Highlights
- Bookmarking
website: https://www.getmatter.com
---

---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.3
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: The standard MediaWiki Action API served at /api.php on every Fandom wiki subdomain (e.g. community.fandom.com, starwars.fandom.com). Provides read/write access via 120 action modules including query,
  name: Fandom MediaWiki Action API
  slug: fandom-mediawiki-action-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://about.fandom.com/newsroom
- group: company
  title: ''
  type: Website
  url: https://www.fandom.com/home
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.fandom.com/wiki/Fandom_Developers_Wiki
- group: docs
  title: ''
  type: Documentation
  url: https://community.fandom.com/wiki/Help:API
- group: docs
  title: ''
  type: APIReference
  url: https://www.mediawiki.org/wiki/API:Main_page
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mediawiki.org/wiki/API:Tutorial
- group: operate
  title: ''
  type: Support
  url: https://community.fandom.com/wiki/Community_Central
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wikia
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fandom.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fandom.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/fandom/authentication/fandom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fandom-authentication.yml
- group: design
  href: https://artifacts.apis.io/fandom/conventions/fandom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fandom-conventions.yml
- group: agent
  href: https://artifacts.apis.io/fandom/mcp/fandom-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fandom-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fandom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fandom/llms/fandom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fandom-llms.txt
- group: auth
  href: https://artifacts.apis.io/fandom/security/fandom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fandom-domain-security.yml
- group: design
  href: https://artifacts.apis.io/fandom/conformance/fandom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fandom-conformance.yml
- group: design
  href: https://artifacts.apis.io/fandom/lifecycle/fandom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fandom-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/fandom/packages/fandom-packages.yml
  title: ''
  type: Packages
  url: packages/fandom-packages.yml
- group: commercial
  href: https://artifacts.apis.io/fandom/terms/fandom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fandom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fandom/privacy/fandom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fandom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fandom/eligibility/fandom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fandom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fandom/ai-preferences/fandom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fandom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fandom/data-license/fandom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fandom-data-license.yml
created: '2026-07-17'
description: Fandom (formerly Wikia) is the world's largest entertainment fan-wiki platform, hosting hundreds of thousands of community-run wikis covering television, film, games, anime, and pop culture. Every Fandom wiki runs on MediaWiki (currently 1.43.9, PHP 8.3) and exposes the standard MediaWiki Action API at /api.php on each wiki subdomain, giving programmatic read and write access to page content, revisions, full-text and OpenSearch search, media files, templates, and account operations. Fandom layers its own extension modules on top of core MediaWiki (create-new-wiki, theme designer, interactive maps, portable infoboxes, embedded video, notifications). Fandom does not publish a bespoke OpenAPI; the self-documenting api.php help endpoint, the Fandom Developers Wiki (dev.fandom.com), and the upstream MediaWiki API docs are the reference surface. This profile was surfaced as a portfolio company of Bessemer Venture Partners and enriched from Fandom's live, public API.
image: https://images.wikia.com/central/images/b/bc/Wiki.png
layout: provider
modified: '2026-10-06'
name: Fandom
nav: Providers
network: true
overview: 'Fandom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Wiki, Media Wiki, and Media.


  Fandom''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, and 18 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 26.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 58.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 27.2
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fandom/fandom-2026-07-25T214221.png
security:
- kind: authentication
  name: Fandom Authentication
  slug: fandom-authentication
  summary_line: session/oauth2/oauth1 · 5 schemes
- kind: domain-security
  name: Fandom Domain Security
  slug: fandom-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Make an authenticated edit
  slug: fandom-authenticated-edit
- name: Read and render a Fandom page
  slug: fandom-read-and-parse-page
- name: Search a Fandom wiki
  slug: fandom-search-wiki-content
slug: fandom
tags:
- Company
- Consumer
- Wiki
- Media Wiki
- Media
- Entertainment
- Community
- Content
- Fan Community
website: https://www.fandom.com/home
---

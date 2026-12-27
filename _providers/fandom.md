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
    error_semantics: false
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
  score: 17.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The standard MediaWiki Action API served at /api.php on every Fandom wiki subdomain (e.g. community.fandom.com, starwars.fandom.com). Provides read/write access via 120 action modules including query,
  name: Fandom MediaWiki Action API
  slug: fandom-mediawiki-action-api
- description: Developer documentation for Fandom's platform, covering APIs, extensions, and integration guides.
  name: Fandom Developer Wiki
  slug: developer-wiki
- description: Fandom API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Fandom API
  slug: fandom-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/fandom/rules/fandom-rules.yml
  title: ''
  type: Spectral
  url: rules/fandom-rules.yml
- group: design
  href: https://artifacts.apis.io/fandom/vocabulary/fandom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fandom-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.mediawiki.org/wiki/Stable_interface_policy
- group: other
  href: https://artifacts.apis.io/fandom/hosts/fandom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fandom-hosts.yml
- group: other
  href: https://artifacts.apis.io/fandom/vendors/fandom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fandom-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://about.fandom.com/newsroom
- group: company
  title: ''
  type: Website
  url: https://www.fandom.com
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
overview: 'Fandom is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Wiki, Media Wiki, and Media.


  The Fandom catalog on APIs.io includes 1 Spectral governance ruleset.


  Fandom''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, and 20 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Fandom API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: fandom-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 29.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.2
  coverage:
    artifact_dirs: 27
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 10.0
    developer_ergonomics: 46.5
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 30.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
- name: make-an-authenticated-edit
  slug: fandom-authenticated-edit
  url: https://artifacts.apis.io/fandom/skills/fandom-authenticated-edit.md
- name: read-and-render-a-fandom-page
  slug: fandom-read-and-parse-page
  url: https://artifacts.apis.io/fandom/skills/fandom-read-and-parse-page.md
- name: search-a-fandom-wiki
  slug: fandom-search-wiki-content
  url: https://artifacts.apis.io/fandom/skills/fandom-search-wiki-content.md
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
website: https://www.fandom.com
---

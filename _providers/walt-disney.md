---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Walt Disney Agentic Access
  operation_count: 2
  slug: walt-disney-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.disneyapi.dev
  baseurl_source: declared
  conformant_ops: 2
  description: Disney character data including films, TV shows, and park attractions
  name: Walt Disney Characters API
  slug: walt-disney-characters-api
artifact_total: 14
collections:
- collection_type: open
  name: Disney Characters API
  slug: open-walt-disney-characters-api
- collection_type: open
  name: Disney Characters API
  slug: open-walt-disney-disney-api
common:
- group: commercial
  href: https://artifacts.apis.io/walt-disney/plans/walt-disney-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walt-disney-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/walt-disney/rate-limits/walt-disney-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/walt-disney-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/walt-disney/finops/walt-disney-finops.yml
  title: ''
  type: FinOps
  url: finops/walt-disney-finops.yml
- group: agent
  href: https://artifacts.apis.io/walt-disney/agentic-access/walt-disney-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/walt-disney-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/walt-disney/security/walt-disney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walt-disney-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-walt-disney-company
- group: company
  title: Walt Disney Company
  type: Website
  url: https://www.disney.com/
- group: start
  title: Disney Characters API
  type: Portal
  url: https://disneyapi.dev/
- group: docs
  title: Disney API Documentation
  type: Documentation
  url: https://disneyapi.dev/docs/
- group: build
  title: Disney Open Source
  type: GitHubOrganization
  url: https://disney.github.io/
- group: build
  title: Disney GitHub Organization
  type: GitHubOrganization
  url: https://github.com/disney
- group: build
  title: Disney Streaming GitHub Organization
  type: GitHubOrganization
  url: https://github.com/disneystreaming
- group: company
  title: Disney Streaming Engineering Blog
  type: Blog
  url: https://medium.com/disney-streaming
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/disney-streaming
- group: start
  title: Disney Developer Portal
  type: Portal
  url: https://developer.disney.com/
created: '2026-03-21'
description: The Walt Disney Company is a leading diversified international family entertainment and media enterprise with operations across media networks, parks and resorts, studio entertainment, and direct-to-consumer streaming. Disney's developer APIs and open source projects enable partners and developers to integrate Disney content, characters, and experiences into their applications.
examples:
- key_count: 2
  name: Walt Disney Listcharacters Example
  slug: walt-disney-listCharacters-example
finops:
- has_sources: true
  method: generated
  name: Walt Disney Finops
  primary_unit: ''
  service_category: Entertainment / Media
  slug: walt-disney-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/walt-disney.png
json_schemas:
- name: Disney Character
  property_count: 13
  slug: walt-disney-character
json_structures:
- name: Walt Disney Character Structure
  property_count: 0
  slug: walt-disney-character-structure
jsonld:
- class_count: 6
  name: Walt Disney Context
  property_count: 11
  slug: walt-disney-context
layout: provider
modified: '2026-05-19'
name: Walt Disney
nav: Providers
network: true
overview: 'Walt Disney publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Characters API. Tagged areas include Fortune 100, Entertainment, Media, Streaming, and Parks.


  The Walt Disney catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Walt Disney''s developer surface includes developer portal, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Walt Disney Plans Pricing
  plan_count: 1
  slug: walt-disney-plans-pricing
press:
- date: ''
  title: Disney's New Advertising Solutions from Global Tech & ...
  url: https://thewaltdisneycompany.com/news/tech-data-showcase-advertising-2026/
- date: ''
  title: The Walt Disney Company and OpenAI reach landmark ...
  url: https://openai.com/index/disney-sora-agreement/
- date: ''
  title: Disney has officially opened the floodgates on AI ...
  url: https://www.facebook.com/comicbookdotcom/posts/disney-has-officially-opened-the-floodgates-on-ai-as-reports-are-now-in-that-the/1264375688889438/
- date: ''
  title: Disney's Groundbreaking AI Deal is Dead.
  url: https://www.disneytouristblog.com/disneys-groundbreaking-ai-deal-is-dead/
- date: ''
  title: The Walt Disney Company and OpenAI Reach Agreement ...
  url: https://thewaltdisneycompany.com/news/disney-openai-sora-agreement/
random_paper: 17
rate_limits:
- limit_count: 1
  name: Walt Disney Rate Limits
  slug: walt-disney-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Walt Disney — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: walt-disney-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Walt Disney API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: walt-disney-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 32.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.4
    catalog_earned_first_party: 0.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 65.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/walt-disney/walt-disney-2026-09-02T170412.png
security:
- kind: domain-security
  name: Walt Disney Domain Security
  slug: walt-disney-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: walt-disney
tags:
- Fortune 100
- Entertainment
- Media
- Streaming
- Parks
- Content
website: https://www.disney.com/
---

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
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ShortsMonkey Agentic Access
  operation_count: 7
  slug: shortsmonkey-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.shortsmonkey.com/v1
  baseurl_source: declared
  description: The Auth API from ShortsMonkey — 1 operation(s) for auth.
  name: ShortsMonkey Auth API
  slug: shortsmonkey-com-auth-api
- baseURL: https://api.shortsmonkey.com/v1
  baseurl_source: declared
  description: The Credits API from ShortsMonkey — 2 operation(s) for credits.
  name: ShortsMonkey Credits API
  slug: shortsmonkey-com-credits-api
- baseURL: https://api.shortsmonkey.com/v1
  baseurl_source: declared
  description: The Rankings API from ShortsMonkey — 2 operation(s) for rankings.
  name: ShortsMonkey Rankings API
  slug: shortsmonkey-com-rankings-api
- baseURL: https://api.shortsmonkey.com/v1
  baseurl_source: declared
  description: The Videos API from ShortsMonkey — 2 operation(s) for videos.
  name: ShortsMonkey Videos API
  slug: shortsmonkey-com-videos-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/shortsmonkey-com/agentic-access/shortsmonkey-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shortsmonkey-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shortsmonkey-com/rate-limits/shortsmonkey-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shortsmonkey-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/shortsmonkey-com/rules/shortsmonkey-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shortsmonkey-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shortsmonkey-com/json-ld/shortsmonkey-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shortsmonkey-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shortsmonkey-com/vocabulary/shortsmonkey-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shortsmonkey-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shortsmonkey-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shortsmonkey-com/data-model/shortsmonkey-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shortsmonkey-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/shortsmonkey-com/changelog/shortsmonkey-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shortsmonkey-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/shortsmonkey-com/conventions/shortsmonkey-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shortsmonkey-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/shortsmonkey-com/authentication/shortsmonkey-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shortsmonkey-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shortsmonkey-com/errors/shortsmonkey-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shortsmonkey-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shortsmonkey-com/conformance/shortsmonkey-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shortsmonkey-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shortsmonkey-com/llms/shortsmonkey-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shortsmonkey-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shortsmonkey-com/hosts/shortsmonkey-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shortsmonkey-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shortsmonkey-com/vendors/shortsmonkey-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shortsmonkey-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shortsmonkey.com/en/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.shortsmonkey.com/en/auth/register?redirect=%2Fen%2Fabout
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shortsmonkey.com/en/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.shortsmonkey.com/en/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.shortsmonkey.com/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.shortsmonkey.com/en/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shortsmonkey.com/en/docs
- group: auth
  href: https://artifacts.apis.io/shortsmonkey-com/security/shortsmonkey-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortsmonkey-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shortsmonkey.com/
created: '2026-11-24'
description: ShortsMonkey provides a YouTube Shorts analysis platform that discovers viral short-form videos from small channels. It scans over 150 regions in real time, offering insights into view counts, engagement metrics, and growth potential for creators and marketers. The service helps users find high‑performing Shorts, track trends, and optimize content strategy across multiple languages and markets.
image: https://www.shortsmonkey.com/og-image.png
json_schemas:
- name: DualDataResponse
  property_count: 4
  slug: shortsmonkey-com-dual-data-response
jsonld:
- class_count: 6
  name: Shortsmonkey Com Context
  property_count: 24
  slug: shortsmonkey-com-context
layout: provider
modified: '2026-11-24'
name: ShortsMonkey
nav: Providers
network: true
overview: 'ShortsMonkey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Auth API, Credits API, Rankings API, and 1 more. Tagged areas include Video Analytics, YouTube, Shorts, Marketing, and Content Creation.


  The ShortsMonkey catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShortsMonkey''s developer surface includes changelog, authentication, signup flow, engineering blog, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 5
  name: ShortsMonkey Rate Limits
  slug: shortsmonkey-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ShortsMonkey API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: shortsmonkey-com-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 46.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.63
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 62.5
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: ShortsMonkey Authentication
  slug: shortsmonkey-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ShortsMonkey Domain Security
  slug: shortsmonkey-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: shortsmonkey-com-getting_started
  url: https://artifacts.apis.io/shortsmonkey-com/skills/shortsmonkey-com-getting_started.md
slug: shortsmonkey-com
tags:
- Video Analytics
- YouTube
- Shorts
- Marketing
- Content Creation
website: https://shortsmonkey.com/
---

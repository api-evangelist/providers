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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Noise Agentic Access
  operation_count: 31
  slug: bringnoise-com-agentic-access
  summary_line: 31 operations
api_count: 1
apis:
- baseURL: https://api.bringnoise.com
  baseurl_source: declared
  description: The Noise blog and comparison pages.
  name: Noise Blog API
  slug: bringnoise-com-blog-api
- baseURL: https://api.bringnoise.com
  baseurl_source: declared
  description: Shows and episodes by topic, similar shows, trending.
  name: Noise Discover API
  slug: bringnoise-com-discover-api
- baseURL: https://api.bringnoise.com
  baseurl_source: declared
  description: One episode with notes, guests and audio address.
  name: Noise Episodes API
  slug: bringnoise-com-episodes-api
- baseURL: https://api.bringnoise.com
  baseurl_source: declared
  description: Hosts and guests heard on podcasts, and listeners' public profiles.
  name: Noise People API
  slug: bringnoise-com-people-api
- baseURL: https://api.bringnoise.com
  baseurl_source: declared
  description: 'Podcast shows on Noise: list, look up, one show with its episodes, page facts.'
  name: Noise Shows API
  slug: bringnoise-com-shows-api
- baseURL: https://api.bringnoise.com
  baseurl_source: declared
  description: What podcasts discuss, by topic, and the stories rising now (Podcast Trends). Counts are distinct shows per week; every quote is the transcript's own line.
  name: Noise Topics API
  slug: bringnoise-com-topics-api
- baseURL: https://api.bringnoise.com
  baseurl_source: declared
  description: 'What was said on podcasts: search moments, full speaker-labelled transcripts, named speakers, coverage (Undertone).'
  name: Noise Transcripts API
  slug: bringnoise-com-transcripts-api
- baseURL: https://api.bringnoise.com
  baseurl_source: declared
  description: 'Fan votes and Q&As shows run: questions, options, standings, short links said on air.'
  name: Noise Votes API
  slug: bringnoise-com-votes-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/bringnoise-com/agentic-access/bringnoise-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bringnoise-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bringnoise-com/rules/bringnoise-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bringnoise-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bringnoise-com/json-ld/bringnoise-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bringnoise-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bringnoise-com/vocabulary/bringnoise-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bringnoise-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bringnoise-com/data-model/bringnoise-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bringnoise-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/bringnoise-com/conventions/bringnoise-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bringnoise-com-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://bringnoise.com/docs/concepts/versioning-and-changes
- group: design
  href: https://artifacts.apis.io/bringnoise-com/lifecycle/bringnoise-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bringnoise-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bringnoise-com/errors/bringnoise-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bringnoise-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bringnoise-com/conformance/bringnoise-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bringnoise-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bringnoise-com/llms/bringnoise-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bringnoise-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bringnoise-com/well-known/bringnoise-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bringnoise-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bringnoise-com/hosts/bringnoise-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bringnoise-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bringnoise-com/vendors/bringnoise-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bringnoise-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bringnoise.com/terms
- group: operate
  title: ''
  type: Support
  url: https://bringnoise.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bringnoise.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://bringnoise.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://bringnoise.com/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.bringnoise.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://bringnoise.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/bringnoise-com/authentication/bringnoise-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bringnoise-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bringnoise-com/security/bringnoise-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bringnoise-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bringnoise.com
- group: docs
  title: ''
  type: Documentation
  url: https://bringnoise.com/docs
created: '2026-12-19'
description: Noise is a podcast audience platform that lets fans vote on guests, submit questions, and interact with hosts across multiple platforms. It provides real‑time audience engagement tools, enabling creators to gather feedback, run polls, and build community around their shows. The service is free for podcast hosts and aims to deepen listener participation, turning passive listeners into active contributors.
image: https://bringnoise.com/og/noise-og.png
json_schemas:
- name: EnvelopeOfListOfBlogPostSummary
  property_count: 4
  slug: bringnoise-com-envelope-of-list-of-blog-post-summary
- name: EnvelopeOfListOfComparisonSummary
  property_count: 4
  slug: bringnoise-com-envelope-of-list-of-comparison-summary
- name: EnvelopeOfListOfDiscSimilar
  property_count: 4
  slug: bringnoise-com-envelope-of-list-of-disc-similar
- name: EnvelopeOfListOfLookupHit
  property_count: 4
  slug: bringnoise-com-envelope-of-list-of-lookup-hit
- name: EnvelopeOfListOfTxIndexRow
  property_count: 4
  slug: bringnoise-com-envelope-of-list-of-tx-index-row
- name: EnvelopeOfListOfTxSpeakerName
  property_count: 4
  slug: bringnoise-com-envelope-of-list-of-tx-speaker-name
jsonld:
- class_count: 120
  name: Bringnoise Com Context
  property_count: 302
  slug: bringnoise-com-context
layout: provider
modified: '2026-12-19'
name: Noise
nav: Providers
network: true
overview: 'Noise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Blog API, Discover API, Episodes API, and 5 more. Tagged areas include Company, Podcasts, Audience Engagement, Community, and Free Platform.


  The Noise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Noise''s developer surface includes support, engineering blog, getting-started guide, API reference, authentication, documentation, and 19 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Noise API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: bringnoise-com-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 45.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 55.8
    discoverability: 83.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Noise Authentication
  slug: bringnoise-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Noise Domain Security
  slug: bringnoise-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bringnoise-com
tags:
- Company
- Podcasts
- Audience Engagement
- Community
- Free Platform
website: https://bringnoise.com
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TweetFeed Agentic Access
  operation_count: 20
  slug: tweetfeed-live-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Blocklist API from TweetFeed — 1 operation(s) for blocklist.
  name: TweetFeed Blocklist API
  slug: tweetfeed-live-blocklist-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Campaigns API from TweetFeed — 5 operation(s) for campaigns.
  name: TweetFeed Campaigns API
  slug: tweetfeed-live-campaigns-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Contributors API from TweetFeed — 1 operation(s) for contributors.
  name: TweetFeed Contributors API
  slug: tweetfeed-live-contributors-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Counts API from TweetFeed — 1 operation(s) for counts.
  name: TweetFeed Counts API
  slug: tweetfeed-live-counts-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Ioc API from TweetFeed — 2 operation(s) for ioc.
  name: TweetFeed Ioc API
  slug: tweetfeed-live-ioc-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Manifest API from TweetFeed — 1 operation(s) for manifest.
  name: TweetFeed Manifest API
  slug: tweetfeed-live-manifest-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Since API from TweetFeed — 3 operation(s) for since.
  name: TweetFeed Since API
  slug: tweetfeed-live-since-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Status API from TweetFeed — 1 operation(s) for status.
  name: TweetFeed Status API
  slug: tweetfeed-live-status-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Taxii2 API from TweetFeed — 1 operation(s) for taxii2.
  name: TweetFeed Taxii2 API
  slug: tweetfeed-live-taxii2-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The Trends API from TweetFeed — 1 operation(s) for trends.
  name: TweetFeed Trends API
  slug: tweetfeed-live-trends-api
- baseURL: https://api.tweetfeed.live
  baseurl_source: declared
  description: The TweetFeed API API from TweetFeed — 3 operation(s) for tweetfeed api.
  name: TweetFeed TweetFeed API
  slug: tweetfeed-live-tweetfeed-api-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/tweetfeed-live/capabilities/tweetfeed-live-capability-edges.yml
  title: TweetFeed Business Capability Map
  type: CapabilityMap
  url: capabilities/tweetfeed-live-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tweetfeed-live/agentic-access/tweetfeed-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tweetfeed-live-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tweetfeed-live/rules/tweetfeed-live-rules.yml
  title: ''
  type: Spectral
  url: rules/tweetfeed-live-rules.yml
- group: design
  href: https://artifacts.apis.io/tweetfeed-live/json-ld/tweetfeed-live-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tweetfeed-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/tweetfeed-live/vocabulary/tweetfeed-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tweetfeed-live-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tweetfeed-live/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tweetfeed-live/data-model/tweetfeed-live-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tweetfeed-live-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tweetfeed-live/security/tweetfeed-live-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tweetfeed-live-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tweetfeed-live/errors/tweetfeed-live-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tweetfeed-live-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tweetfeed-live/conformance/tweetfeed-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tweetfeed-live-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tweetfeed-live/llms/tweetfeed-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tweetfeed-live-llms.txt
- group: auth
  href: https://artifacts.apis.io/tweetfeed-live/well-known/tweetfeed-live-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tweetfeed-live-security.txt
- group: agent
  href: https://artifacts.apis.io/tweetfeed-live/well-known/tweetfeed-live-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tweetfeed-live-well-known.yml
- group: other
  href: https://artifacts.apis.io/tweetfeed-live/hosts/tweetfeed-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tweetfeed-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/tweetfeed-live/vendors/tweetfeed-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tweetfeed-live-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tweetfeed.live/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tweetfeed.live/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://tweetfeed.live/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tweetfeed.live/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://tweetfeed.live/llms.txt
- group: auth
  href: https://artifacts.apis.io/tweetfeed-live/security/tweetfeed-live-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tweetfeed-live-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tweetfeed-live/security/tweetfeed-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tweetfeed-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tweetfeed.live/
created: '2026-11-27'
description: TweetFeed provides free, real-time feeds of Indicators of Compromise (IOCs) sourced from Twitter/X. It aggregates threat intelligence such as malicious URLs, domains, IPs, and file hashes shared by the security community, updating every 15 minutes in CSV, JSON, and RSS formats. The service aims to support analysts, researchers, and automated tools with timely, actionable threat data without requiring registration.
image: https://tweetfeed.live/img/TweetFeed_card_og.png
json_schemas:
- name: CountsDocument
  property_count: 3
  slug: tweetfeed-live-counts-document
- name: IocLookupResult
  property_count: 11
  slug: tweetfeed-live-ioc-lookup-result
- name: Ioc
  property_count: 8
  slug: tweetfeed-live-ioc
- name: ManifestDocument
  property_count: 8
  slug: tweetfeed-live-manifest-document
- name: StatusDocument
  property_count: 10
  slug: tweetfeed-live-status-document
- name: TrendsDocument
  property_count: 4
  slug: tweetfeed-live-trends-document
jsonld:
- class_count: 19
  name: Tweetfeed Live Context
  property_count: 97
  slug: tweetfeed-live-context
layout: provider
modified: '2026-11-27'
name: TweetFeed
nav: Providers
network: true
overview: 'TweetFeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Blocklist API, Campaigns API, Contributors API, and 8 more. Tagged areas include Threat Intelligence, IOC Feeds, Twitter / X, Free Feed, and Threat Hunting.


  The TweetFeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TweetFeed''s developer surface includes documentation, changelog, API reference, and 20 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TweetFeed API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 6
  slug: tweetfeed-live-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 42.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 40.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 22.6
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: TweetFeed Domain Security
  slug: tweetfeed-live-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TweetFeed Vulnerability Disclosure
  slug: tweetfeed-live-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tweetfeed-live
tags:
- Threat Intelligence
- IOC Feeds
- Twitter / X
- Free Feed
- Threat Hunting
website: https://tweetfeed.live/
---

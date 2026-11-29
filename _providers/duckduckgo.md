---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Duck.ai is DuckDuckGo's anonymizing proxy in front of third-party LLMs. Free tier currently includes Anthropic Claude 4.5 Haiku, Meta Llama 4 Scout, Mistral Small 3 24B, OpenAI GPT-4o mini / GPT-5 min
  name: Duck.ai Anonymous AI Chat
  slug: duck-ai
- description: Tracker Radar is the open dataset that powers DuckDuckGo's tracker and fingerprinting protection. It is a JSON corpus of the most common third-party domains on the web, with metadata covering behavior
  name: DuckDuckGo Tracker Radar Dataset
  slug: tracker-radar
- description: 'The !bang system - in place since 2008 and now spanning thousands of destinations - lets a query like "!w filter bubble" 302-redirect to the destination site''s own search (Wikipedia in that example). '
  name: DuckDuckGo !Bang Redirector
  slug: bang-redirector
- baseURL: https://api.duckduckgo.com
  baseurl_source: declared
  description: Zero-click answers, abstracts, definitions and disambiguations.
  name: DuckDuckGo Instant Answers API
  phrasing_intents:
  - id: getInstantAnswer
    intent: Get a zero-click instant answer
    question: What does DuckDuckGo show in the instant answer box for a query?
  phrasing_ops: 1
  slug: duckduckgo-instant-answers-api
artifact_total: 21
collections:
- collection_type: open
  name: DuckDuckGo Instant Answer Bangs API
  slug: open-duckduckgo-bangs-api
- collection_type: open
  name: DuckDuckGo Instant Answer Instant Answers API
  slug: open-duckduckgo-instant-answers-api
common:
- group: other
  href: https://artifacts.apis.io/duckduckgo/capabilities/duckduckgo-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/duckduckgo-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/duckduckgo/tracker-radar/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/duckduckgo/tracker-radar/releases
- group: auth
  href: https://artifacts.apis.io/duckduckgo/security/duckduckgo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duckduckgo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duckduckgo/security/duckduckgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duckduckgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duckduckgo.com/
- group: start
  title: ''
  type: Portal
  url: https://duckduckgo.com/duckduckgo-help-pages/
- group: company
  title: ''
  type: Blog
  url: https://spreadprivacy.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://spreadprivacy.com/rss/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/duckduckgo
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/duckduckgo
- group: other
  title: DuckDuckGo Browser
  type: Browser
  url: https://duckduckgo.com/app
- group: other
  title: Duck.ai
  type: AIChat
  url: https://duck.ai/
- group: other
  title: ''
  type: EmailProtection
  url: https://duckduckgo.com/email/
- group: commercial
  title: ''
  type: PrivacyPro
  url: https://duckduckgo.com/privacy-pro
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duckduckgo.com/privacy
- group: commercial
  href: https://artifacts.apis.io/duckduckgo/plans/duckduckgo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duckduckgo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/duckduckgo/rate-limits/duckduckgo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/duckduckgo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/duckduckgo/finops/duckduckgo-finops.yml
  title: ''
  type: FinOps
  url: finops/duckduckgo-finops.yml
- group: design
  href: https://artifacts.apis.io/duckduckgo/vocabulary/duckduckgo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duckduckgo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/duckduckgo/json-ld/duckduckgo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duckduckgo-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://duck.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/duckduckgo/privacy/duckduckgo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duckduckgo-privacy-policy.yml
created: '2026-05-23'
description: DuckDuckGo is an independent online-privacy company best known for its tracker-free search engine and the DuckDuckGo Browser (iOS, Android, macOS, Windows). It operates the public Instant Answer API at api.duckduckgo.com (free, JSON/XML), the Duck.ai anonymous AI-chat proxy at duck.ai (routes to Anthropic Claude, OpenAI GPT, Meta Llama, Mistral models without storing or training on prompts), the Tracker Radar open dataset (CC BY-NC-SA), Email Protection (@duck.com forwarding addresses), and Privacy Pro (VPN + Personal Information Removal + Identity Theft Restoration).
examples:
- key_count: 2
  name: Instant Answer Bang Example
  slug: instant-answer-bang-example
- key_count: 2
  name: Instant Answer Calc Example
  slug: instant-answer-calc-example
- key_count: 2
  name: Instant Answer Topic Example
  slug: instant-answer-topic-example
- key_count: 14
  name: Tracker Radar Domain Example
  slug: tracker-radar-domain-example
finops:
- has_sources: true
  method: generated
  name: DuckDuckGo Finops
  primary_unit: ''
  service_category: ''
  slug: duckduckgo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duckduckgo.png
json_schemas:
- name: DuckDuckGo Instant Answer Response
  property_count: 21
  slug: instant-answer-response
- name: DuckDuckGo Tracker Radar Domain Record
  property_count: 14
  slug: tracker-radar-domain
json_structures:
- name: Instant Answer Response Structure
  property_count: 0
  slug: instant-answer-response-structure
jsonld:
- class_count: 22
  name: Duckduckgo Context
  property_count: 5
  slug: duckduckgo-context
layout: provider
modified: '2026-05-23'
name: DuckDuckGo
nav: Providers
network: true
overview: 'DuckDuckGo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Instant Answers API, and 3 more. Tagged areas include Search, Privacy, Browser, AI Chat, and Email Protection.


  The DuckDuckGo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  DuckDuckGo''s developer surface includes developer portal, engineering blog, and 21 more developer resources.'
plans:
- name: DuckDuckGo Plans Pricing
  plan_count: 6
  slug: duckduckgo-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: DuckDuckGo Rate Limits
  slug: duckduckgo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: DuckDuckGo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: duckduckgo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: DuckDuckGo — instant answer rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: instant-answer-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 39.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.72
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 27.3
    contract_quality: 62.9
    developer_ergonomics: 21.4
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 40.7
  provenance:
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
    score: 20.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/duckduckgo/duckduckgo-2026-06-20T180307.png
security:
- kind: domain-security
  name: DuckDuckGo Domain Security
  slug: duckduckgo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DuckDuckGo Vulnerability Disclosure
  slug: duckduckgo-vulnerability-disclosure
  summary_line: no policy recorded
slug: duckduckgo
tags:
- Search
- Privacy
- Browser
- AI Chat
- Email Protection
- VPN
- Trackers
- Identity
website: https://duckduckgo.com/
---

---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The CultureBiz Chapter Lock API from Chinese Narrative Chapter Lock — 1 operation(s) for culturebiz chapter lock.
  name: Chinese Narrative Chapter Lock CultureBiz Chapter Lock API
  slug: chinese-narrative-chapter-lock-culturebiz-chapter-lock-api
- description: The Docs API from Chinese Narrative Chapter Lock — 1 operation(s) for docs.
  name: Chinese Narrative Chapter Lock Docs API
  slug: chinese-narrative-chapter-lock-docs-api
- description: The Examples API from Chinese Narrative Chapter Lock — 1 operation(s) for examples.
  name: Chinese Narrative Chapter Lock Examples API
  slug: chinese-narrative-chapter-lock-examples-api
- description: The Go API from Chinese Narrative Chapter Lock — 1 operation(s) for go.
  name: Chinese Narrative Chapter Lock Go API
  slug: chinese-narrative-chapter-lock-go-api
- description: The Health API from Chinese Narrative Chapter Lock — 1 operation(s) for health.
  name: Chinese Narrative Chapter Lock Health API
  slug: chinese-narrative-chapter-lock-health-api
- description: The Lock API from Chinese Narrative Chapter Lock — 1 operation(s) for lock.
  name: Chinese Narrative Chapter Lock Lock API
  slug: chinese-narrative-chapter-lock-lock-api
- description: The Metrics API from Chinese Narrative Chapter Lock — 1 operation(s) for metrics.
  name: Chinese Narrative Chapter Lock Metrics API
  slug: chinese-narrative-chapter-lock-metrics-api
- description: The Use API from Chinese Narrative Chapter Lock — 2 operation(s) for use.
  name: Chinese Narrative Chapter Lock Use API
  slug: chinese-narrative-chapter-lock-use-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/chinese-narrative-chapter-lock/capabilities/chinese-narrative-chapter-lock-capability-edges.yml
  title: Chinese Narrative Chapter Lock Business Capability Map
  type: CapabilityMap
  url: capabilities/chinese-narrative-chapter-lock-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/chinese-narrative-chapter-lock/overlays/chinese-narrative-chapter-lock-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chinese-narrative-chapter-lock-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chinese-narrative-chapter-lock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://culturebiz-xianxia-lock.onrender.com
- group: auth
  href: https://artifacts.apis.io/chinese-narrative-chapter-lock/security/chinese-narrative-chapter-lock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinese-narrative-chapter-lock-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/chinese-narrative-chapter-lock/llms/chinese-narrative-chapter-lock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chinese-narrative-chapter-lock-llms.txt
- group: commercial
  href: https://artifacts.apis.io/chinese-narrative-chapter-lock/plans/chinese-narrative-chapter-lock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chinese-narrative-chapter-lock-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chinese-narrative-chapter-lock/rate-limits/chinese-narrative-chapter-lock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chinese-narrative-chapter-lock-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://rapidapi.com/zhongzhir/api/chinese-narrative-chapter-lock/pricing
created: '2026-09-05'
description: A chapter-scoped terminology-locking REST API for CN→EN webnovel (xianxia/cultivation) localization. It locks genre conventions, honorifics, ranks, sect and character names from pasted buyer text and exports a two-column glossary CSV for downstream MT/CAT tools like DeepL or Crowdin. It is not a full novel MT engine and does not host novels; consistency is per-paste.
image: https://rapidapi-prod-apis.s3.amazonaws.com/4faa5ef5-939d-444c-bfc8-8d868e9bd6de.png
layout: provider
modified: '2026-09-05'
name: Chinese Narrative Chapter Lock
nav: Providers
network: true
overview: 'Chinese Narrative Chapter Lock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including CultureBiz Chapter Lock API, Docs API, Examples API, and 5 more. Tagged areas include Localization, Translation, Natural Language Processing, Terminology Management, and Cat.


  The Chinese Narrative Chapter Lock catalog on APIs.io includes 1 Spectral governance ruleset.


  Chinese Narrative Chapter Lock''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Chinese Narrative Chapter Lock Plans Pricing
  plan_count: 2
  slug: chinese-narrative-chapter-lock-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Chinese Narrative Chapter Lock Rate Limits
  slug: chinese-narrative-chapter-lock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Chinese Narrative Chapter Lock API Rules
  rule_count: 34
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 1
  slug: chinese-narrative-chapter-lock-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 8.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 18.0
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 25.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chinese-narrative-chapter-lock/chinese-narrative-chapter-lock-2026-10-11T102914.png
security:
- kind: authentication
  name: Chinese Narrative Chapter Lock Authentication
  slug: chinese-narrative-chapter-lock-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Chinese Narrative Chapter Lock Domain Security
  slug: chinese-narrative-chapter-lock-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Lock a chapter's terminology for CN→EN webnovel translation
  slug: chinese-narrative-chapter-lock-lock-a-chapter
  url: https://artifacts.apis.io/chinese-narrative-chapter-lock/skills/chinese-narrative-chapter-lock-lock-a-chapter.md
slug: chinese-narrative-chapter-lock
tags:
- Localization
- Translation
- Natural Language Processing
- Terminology Management
- Cat
- MT-preprocessing
- Chinese Language
- Web Novels
- Publishing
- Entertainment
website: https://culturebiz-xianxia-lock.onrender.com
---

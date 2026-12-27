---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Pineprompt Agentic Access
  operation_count: 59
  slug: pineprompt-com-agentic-access
  summary_line: 59 operations · 22 acting
api_count: 1
apis:
- description: API for Pineprompt platform providing access to organization, project, monitor, prompt, brand, and tag resources.
  name: Pineprompt API
  slug: pineprompt-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: Aggregated metrics computed across the project's analyzed responses. Every analytics endpoint accepts a `start_date` and `end_date` together with a shared set of filter axes (platforms, countries, mon
  name: Pineprompt Analytics API
  slug: pineprompt-com-analytics-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: A brand mention is a single occurrence of a tracked brand inside an AI response, recorded together with its position in the answer and its sentiment score. Brand mentions are read-only.
  name: Pineprompt Brand Mentions API
  slug: pineprompt-com-brand-mentions-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: 'Brands are the entities matched against platform answers: your own brand and any competitors you would like to track. Brand matches are what drive share of voice, sentiment, and citation tracking. Bra'
  name: Pineprompt Brands API
  slug: pineprompt-com-brands-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: 'A citation is a single URL that an AI platform linked to inside a response. Pineprompt aggregates citations into sources, which lets you see which pages drive your visibility over time. Citations are '
  name: Pineprompt Citations API
  slug: pineprompt-com-citations-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: Inspect the API key and the active organization, together with the abilities the key currently holds and the projects it may act in.
  name: Pineprompt Me API
  slug: pineprompt-com-me-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: A monitor is a configured daily run. Each monitor binds a set of prompts to one or more AI platforms in a chosen country and language. While a monitor is active, Pineprompt runs it once per day on you
  name: Pineprompt Monitors API
  slug: pineprompt-com-monitors-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: An organization is the top-level billing entity and tenant boundary in Pineprompt. Every project, member, monitor, prompt, brand, and source belongs to exactly one organization.
  name: Pineprompt Organizations API
  slug: pineprompt-com-organizations-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: A project represents a single brand or site you would like to monitor. Each project owns its own prompts, brands, monitors, and sources.
  name: Pineprompt Projects API
  slug: pineprompt-com-projects-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: A prompt is a single question that the monitor asks each platform on every run. Each prompt belongs to exactly one monitor.
  name: Pineprompt Prompts API
  slug: pineprompt-com-prompts-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: A response is a single rendered answer from an AI platform to a single prompt on a single run. Each response captures the raw text, the platform that produced it, and the country and language the moni
  name: Pineprompt Responses API
  slug: pineprompt-com-responses-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: Segments group brands into named cohorts, such as `Direct Competitors` or `Enterprise Competitors`. A single brand may belong to multiple segments, and you may use segments to filter the dashboard. Ev
  name: Pineprompt Segments API
  slug: pineprompt-com-segments-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: A source is a URL that a platform cited inside an answer. Pineprompt tracks sources over time so that you may see which pages drive your visibility. Sources are read-only.
  name: Pineprompt Sources API
  slug: pineprompt-com-sources-api
- baseURL: https://pineprompt.com
  baseurl_source: declared
  description: Tags are user-defined labels you may attach to prompts to classify them, for example `branded`, `non-branded`, or `review`. Every new project is seeded with these three defaults, and you may filter vi
  name: Pineprompt Tags API
  slug: pineprompt-com-tags-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/pineprompt-com/capabilities/pineprompt-com-capability-edges.yml
  title: Pineprompt Business Capability Map
  type: CapabilityMap
  url: capabilities/pineprompt-com-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://pineprompt.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://pineprompt.com/docs/quickstart
- group: agent
  href: https://artifacts.apis.io/pineprompt-com/agentic-access/pineprompt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pineprompt-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pineprompt-com/rate-limits/pineprompt-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pineprompt-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pineprompt-com/plans/pineprompt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pineprompt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pineprompt-com/rules/pineprompt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pineprompt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pineprompt-com/json-ld/pineprompt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pineprompt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pineprompt-com/vocabulary/pineprompt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pineprompt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pineprompt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pineprompt-com/data-model/pineprompt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pineprompt-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pineprompt-com/changelog/pineprompt-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pineprompt-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/pineprompt-com/conventions/pineprompt-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pineprompt-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pineprompt-com/authentication/pineprompt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pineprompt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pineprompt-com/errors/pineprompt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pineprompt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pineprompt-com/conformance/pineprompt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pineprompt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pineprompt-com/llms/pineprompt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pineprompt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pineprompt-com/well-known/pineprompt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pineprompt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pineprompt-com/hosts/pineprompt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pineprompt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pineprompt-com/vendors/pineprompt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pineprompt-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://pineprompt.com/changelog
- group: auth
  href: https://artifacts.apis.io/pineprompt-com/security/pineprompt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pineprompt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pineprompt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pineprompt.com/docs
- group: company
  title: ''
  type: Blog
  url: https://pineprompt.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pineprompt.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pineprompt.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pineprompt.com/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://pineprompt.com/contact
created: '2026-11-21'
description: Pineprompt provides an AI visibility platform that helps marketing teams track how their brand is mentioned across AI-powered search and chat tools. It offers features such as brand mention tracking, sentiment analysis, citation tracking, competitor discovery, prompt tracking, and share‑of‑voice scoring. Pricing starts at $99 per month, and the service integrates with major AI models like ChatGPT, Gemini, Claude, and others to give a comprehensive view of AI‑generated brand presence.
image: https://pineprompt.com/assets/og-image.png
jsonld:
- class_count: 72
  name: Pineprompt Com Context
  property_count: 98
  slug: pineprompt-com-context
layout: provider
modified: '2026-11-21'
name: Pineprompt
nav: Providers
network: true
overview: 'Pineprompt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Analytics API, Brand Mentions API, Brands API, and 11 more. Tagged areas include Artificial Intelligence, Marketing, Brands, Visibility, and Analytics.


  The Pineprompt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pineprompt''s developer surface includes API reference, getting-started guide, changelog, authentication, documentation, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Pineprompt Plans Pricing
  plan_count: 4
  slug: pineprompt-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Pineprompt Rate Limits
  slug: pineprompt-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Pineprompt API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 8
  slug: pineprompt-com-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 71.0
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pineprompt Authentication
  slug: pineprompt-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pineprompt Domain Security
  slug: pineprompt-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: pineprompt-com-brand-management
  slug: pineprompt-com-brand-management
  url: https://artifacts.apis.io/pineprompt-com/skills/pineprompt-com-brand-management.md
- name: pineprompt-com-create-and-retrieve-prompt
  slug: pineprompt-com-create-and-retrieve-prompt
  url: https://artifacts.apis.io/pineprompt-com/skills/pineprompt-com-create-and-retrieve-prompt.md
- name: pineprompt-com-create-project
  slug: pineprompt-com-create-project
  url: https://artifacts.apis.io/pineprompt-com/skills/pineprompt-com-create-project.md
- name: pineprompt-com-monitor-lifecycle
  slug: pineprompt-com-monitor-lifecycle
  url: https://artifacts.apis.io/pineprompt-com/skills/pineprompt-com-monitor-lifecycle.md
slug: pineprompt-com
tags:
- Artificial Intelligence
- Marketing
- Brands
- Visibility
- Analytics
- Platform
website: https://pineprompt.com/
---

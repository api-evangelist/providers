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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Orbator provides a free AI visibility service that checks whether large language models recommend your business, offering monitoring, case studies, and a dashboard.
  name: Orbator API
  slug: orbator-api
- baseURL: https://api.orbator.io
  baseurl_source: declared
  description: 'Orbator API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Orbator API
  slug: orbator-io-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/orbator-io/rules/orbator-io-rules.yml
  title: ''
  type: Spectral
  url: rules/orbator-io-rules.yml
- group: design
  href: https://artifacts.apis.io/orbator-io/vocabulary/orbator-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbator-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/orbator-io/conformance/orbator-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbator-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orbator-io/llms/orbator-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbator-io-llms.txt
- group: other
  href: https://artifacts.apis.io/orbator-io/hosts/orbator-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbator-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbator-io/vendors/orbator-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbator-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orbator.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.orbator.io/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbator.io/privacy
- group: start
  title: ''
  type: Login
  url: https://www.orbator.io/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.orbator.io/guides/get-recommended-by-chatgpt
- group: company
  title: ''
  type: Blog
  url: https://www.orbator.io/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.orbator.io</code
- group: docs
  title: ''
  type: APIReference
  url: https://www.orbator.io/developers
- group: auth
  href: https://artifacts.apis.io/orbator-io/security/orbator-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbator-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbator.io/
coverage:
  checked: '2026-11-20'
  detail: Main website renders via JavaScript, no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.orbator.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Orbitor provides a free AI visibility service that checks whether large language models like ChatGPT, Claude, Gemini, Perplexity, and Grok recommend your business. It offers weekly monitoring, case studies, and a dashboard to track AI citations across multiple sources, helping businesses stay visible in AI-driven search results. The platform includes pricing plans, a sign‑in portal, and links to terms, privacy, and help resources.
image: https://www.orbator.io/og-image.png
layout: provider
modified: '2026-11-20'
name: Orbator
nav: Providers
network: true
overview: 'Orbator is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Visibility, Marketing, Analytics, and Software-as-a-Service.


  The Orbator catalog on APIs.io includes 1 Spectral governance ruleset.


  Orbator''s developer surface includes support, documentation, engineering blog, API reference, and 12 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Orbator API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: orbator-io-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 23.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 23.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbator Domain Security
  slug: orbator-io-domain-security
  summary_line: TLSv1.3
slug: orbator-io
tags:
- Artificial Intelligence
- Visibility
- Marketing
- Analytics
- Software-as-a-Service
website: https://orbator.io/
---

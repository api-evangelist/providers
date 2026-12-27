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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.heyhooky.com
  baseurl_source: declared
  description: 'Hooky API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hooky API
  slug: heyhooky-com-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/heyhooky-com/rules/heyhooky-com-rules.yml
  title: ''
  type: Spectral
  url: rules/heyhooky-com-rules.yml
- group: design
  href: https://artifacts.apis.io/heyhooky-com/vocabulary/heyhooky-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heyhooky-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/heyhooky-com/conformance/heyhooky-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heyhooky-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heyhooky-com/llms/heyhooky-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyhooky-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/heyhooky-com/well-known/heyhooky-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heyhooky-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/heyhooky-com/hosts/heyhooky-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyhooky-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/heyhooky-com/packages/heyhooky-com-packages.yml
  title: ''
  type: SDKs
  url: packages/heyhooky-com-packages.yml
- group: build
  href: https://artifacts.apis.io/heyhooky-com/packages/heyhooky-com-packages.yml
  title: ''
  type: Packages
  url: packages/heyhooky-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyhooky.com/en/terms/
- group: operate
  title: ''
  type: Support
  url: https://heyhooky.com/en/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyhooky.com/en/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://heyhooky.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://heyhooky.com/blog/
- group: auth
  href: https://artifacts.apis.io/heyhooky-com/security/heyhooky-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyhooky-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyhooky.com/
coverage:
  checked: '2026-11-11'
  detail: Documentation is provided as HTML pages without any machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://heyhooky.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hooky provides a live chat and AI agent solution for websites, offering a free chat widget that can be installed in minutes on platforms like WordPress, Shopify, and PrestaShop. Users can respond from their phone, and when away, the AI agent replies using product data. The service supports multiple languages and includes features such as customizable branding, analytics, and integration with popular e‑commerce tools.
image: https://heyhooky.com/assets/og/fr.png
layout: provider
modified: '2026-11-11'
name: Hooky
nav: Providers
network: true
overview: 'Hooky is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chat, Artificial Intelligence, Live Chat, E-Commerce, and Multilingual.


  The Hooky catalog on APIs.io includes 1 Spectral governance ruleset.


  Hooky''s developer surface includes support, documentation, engineering blog, and 12 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Hooky API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: heyhooky-com-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 22.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.32
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 13.3
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heyhooky-com/heyhooky-com-2026-12-08T214522.png
security:
- kind: domain-security
  name: Hooky Domain Security
  slug: heyhooky-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: heyhooky-com
tags:
- Chat
- Artificial Intelligence
- Live Chat
- E-Commerce
- Multilingual
website: https://heyhooky.com/
---

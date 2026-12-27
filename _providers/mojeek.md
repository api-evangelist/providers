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
- description: Mojeek provides a Web Search API and Site Search API for developers to embed search functionality.
  name: Mojeek Search API
  slug: mojeek-search-api
- baseURL: https://api.mojeek.com
  baseurl_source: declared
  description: 'Mojeek API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-10-27); not the provider''s own document.'
  name: Mojeek API
  slug: mojeek-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/mojeek/capabilities/mojeek-capability-edges.yml
  title: Mojeek Business Capability Map
  type: CapabilityMap
  url: capabilities/mojeek-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/mojeek/rules/mojeek-rules.yml
  title: ''
  type: Spectral
  url: rules/mojeek-rules.yml
- group: design
  href: https://artifacts.apis.io/mojeek/vocabulary/mojeek-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mojeek-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/mojeek/security/mojeek-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mojeek-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mojeek/authentication/mojeek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mojeek-authentication.yml
- group: design
  href: https://artifacts.apis.io/mojeek/conformance/mojeek-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mojeek-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mojeek/well-known/mojeek-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mojeek-security.txt
- group: agent
  href: https://artifacts.apis.io/mojeek/well-known/mojeek-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mojeek-well-known.yml
- group: other
  href: https://artifacts.apis.io/mojeek/hosts/mojeek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mojeek-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mojeek.com/about/terms.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mojeek.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mojeek.com/about/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mojeek.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mojeek
- group: auth
  href: https://artifacts.apis.io/mojeek/security/mojeek-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mojeek-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mojeek/security/mojeek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mojeek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mojeek.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mojeek.com/support/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.mojeek.com/services/search/web-search-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mojeek.com/support/api/search/quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://www.mojeek.com/support/
- group: company
  title: ''
  type: Blog
  url: https://blog.mojeek.com/
- group: commercial
  href: https://artifacts.apis.io/mojeek/terms/mojeek-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mojeek-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mojeek/privacy/mojeek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mojeek-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mojeek/eligibility/mojeek-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mojeek-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mojeek/ai-preferences/mojeek-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mojeek-ai-preferences.yml
coverage:
  checked: '2026-10-27'
  detail: Mojeek's documentation provides API guides but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications are publicly available.
  evidence:
  - status: 404
    url: https://www.mojeek.com/openapi.json
  - status: 404
    url: https://www.mojeek.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Mojeek is an independent search engine company offering alternative web search services. It provides a Web Search API, Site Search API, and customizable search boxes for developers and businesses. Mojeek emphasizes privacy, community support, and open access to its search technology, with documentation, pricing, and support resources available online.
layout: provider
modified: '2026-10-27'
name: Mojeek
nav: Providers
network: true
overview: 'Mojeek is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Search, Privacy, Open Source, and Community.


  The Mojeek catalog on APIs.io includes 1 Spectral governance ruleset.


  Mojeek''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 20 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Mojeek API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: mojeek-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 30.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 13.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 28.6
  previous_composite: 32.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mojeek/mojeek-2026-11-03T135804.png
security:
- kind: authentication
  name: Mojeek Authentication
  slug: mojeek-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mojeek Domain Security
  slug: mojeek-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mojeek Vulnerability Disclosure
  slug: mojeek-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mojeek
tags:
- Search
- Privacy
- Open Source
- Community
website: https://www.mojeek.com/
---

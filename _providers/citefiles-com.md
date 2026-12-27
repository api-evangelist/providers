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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Cite Files API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Cite Files API
  slug: citefiles-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/citefiles-com/rules/citefiles-com-rules.yml
  title: ''
  type: Spectral
  url: rules/citefiles-com-rules.yml
- group: design
  href: https://artifacts.apis.io/citefiles-com/vocabulary/citefiles-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citefiles-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/citefiles-com/changelog/citefiles-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/citefiles-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://citefiles.com/contact
- group: design
  href: https://artifacts.apis.io/citefiles-com/conformance/citefiles-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citefiles-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citefiles-com/llms/citefiles-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citefiles-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/citefiles-com/well-known/citefiles-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citefiles-com-security.txt
- group: agent
  href: https://artifacts.apis.io/citefiles-com/well-known/citefiles-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citefiles-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/citefiles-com/hosts/citefiles-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citefiles-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/citefiles-com/vendors/citefiles-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citefiles-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citefiles.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citefiles.com/privacy
- group: start
  title: ''
  type: Login
  url: https://citefiles.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://citefiles.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://citefiles.com/methodology/changelog
- group: auth
  href: https://artifacts.apis.io/citefiles-com/security/citefiles-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citefiles-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/citefiles-com/security/citefiles-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citefiles-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citefiles.com/
- group: commercial
  href: https://artifacts.apis.io/citefiles-com/terms/citefiles-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citefiles-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citefiles-com/privacy/citefiles-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citefiles-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citefiles-com/eligibility/citefiles-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citefiles-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citefiles-com/ai-preferences/citefiles-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citefiles-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/citefiles-com/data-license/citefiles-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citefiles-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite docs pages.
  evidence:
  - status: 200
    url: https://citefiles.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Cite Files provides free AI crawler access and an llms.txt checker, testing edge-level crawler blocking, robots.txt, sitemaps, and generating missing files from a site's own published text. It helps ensure that AI assistants can reach, read, and cite websites accurately, without fabricating facts. The service offers a free tier and aims to improve transparency for web content accessibility to AI models.
image: https://citefiles.com/og.png
layout: provider
modified: '2026-11-03'
name: Cite Files
nav: Providers
network: true
overview: 'Cite Files is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Crawling, Accessibility, and Open Source.


  The Cite Files catalog on APIs.io includes 1 Spectral governance ruleset.


  Cite Files'' developer surface includes changelog, documentation, and 21 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Cite Files API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: citefiles-com-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 26.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.88
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citefiles-com/citefiles-com-2026-12-08T200115.png
security:
- kind: domain-security
  name: Cite Files Domain Security
  slug: citefiles-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cite Files Vulnerability Disclosure
  slug: citefiles-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: citefiles-com
tags:
- Company
- Artificial Intelligence
- Crawling
- Accessibility
- Open Source
website: https://citefiles.com/
---

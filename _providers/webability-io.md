---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: WebAbility Agentic Access
  operation_count: 4
  slug: webability-io-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.webability.io
  baseurl_source: declared
  description: Public contact and lead forms on webability.io.
  name: WebAbility Forms API
  slug: webability-io-forms-api
- baseURL: https://api.webability.io
  baseurl_source: declared
  description: Run and retrieve accessibility scans against WCAG 2.2.
  name: WebAbility Scans API
  slug: webability-io-scans-api
artifact_total: 10
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webability.io/terms-of-use
- group: docs
  title: ''
  type: APIReference
  url: https://www.webability.io/llms-full.txt
- group: agent
  href: https://artifacts.apis.io/webability-io/agentic-access/webability-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webability-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/webability-io/plans/webability-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webability-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webability-io/rules/webability-io-rules.yml
  title: ''
  type: Spectral
  url: rules/webability-io-rules.yml
- group: design
  href: https://artifacts.apis.io/webability-io/json-ld/webability-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webability-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/webability-io/vocabulary/webability-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webability-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webability-io/data-model/webability-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webability-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/webability-io/cli/webability-io-cli.yml
  title: ''
  type: CLI
  url: cli/webability-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/webability-io/security/webability-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/webability-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/webability-io/errors/webability-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webability-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webability-io/conformance/webability-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webability-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webability-io/llms/webability-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webability-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/webability-io/well-known/webability-io-webability-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webability-io-webability-security.txt
- group: auth
  href: https://artifacts.apis.io/webability-io/well-known/webability-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webability-io-security.txt
- group: agent
  href: https://artifacts.apis.io/webability-io/well-known/webability-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webability-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/webability-io/hosts/webability-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webability-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/webability-io/vendors/webability-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webability-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.webability.io/industries/media
- group: auth
  href: https://artifacts.apis.io/webability-io/scopes/webability-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/webability-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/webability-io/authentication/webability-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webability-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webability-io/security/webability-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webability-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webability-io/security/webability-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webability-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webability.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.webability.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.webability.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webability.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.webability.io/blog
created: '2026-11-28'
description: WebAbility provides AI‑enhanced web accessibility tools that help organizations achieve ADA, WCAG, Section 508 and global accessibility compliance. Their platform scans websites, identifies issues, and automatically generates fixes for color contrast, alt text, PDF accessibility, and more. It offers a free accessibility checker, paid monitoring, and integration guides for WordPress, Shopify, Wix, and other CMSs, serving government, finance, education, retail, and healthcare sectors.
image: https://www.webability.io/images/og_webability.png
jsonld:
- class_count: 2
  name: Webability Io Context
  property_count: 7
  slug: webability-io-context
layout: provider
modified: '2026-11-28'
name: WebAbility
nav: Providers
network: true
overview: 'WebAbility publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Forms API and Scans API. Tagged areas include Company, Accessibility, Artificial Intelligence, Compliance, and Software-as-a-Service.


  The WebAbility catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WebAbility''s developer surface includes API reference, CLI, authentication, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: WebAbility Plans Pricing
  plan_count: 3
  slug: webability-io-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: WebAbility API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: webability-io-rules
scopes:
- name: WebAbility Scopes
  scope_count: 4
  slug: webability-io-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.81
      facet: regulatory
      mean: 15.1
      score: 40.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.17
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 39.5
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WebAbility Authentication
  slug: webability-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: WebAbility Domain Security
  slug: webability-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WebAbility Vulnerability Disclosure
  slug: webability-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: webability-io
tags:
- Company
- Accessibility
- Artificial Intelligence
- Compliance
- Software-as-a-Service
website: https://webability.io/
---

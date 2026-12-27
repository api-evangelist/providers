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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://account.abblix.com
  baseurl_source: declared
  description: The Connect API from Abblix — 2 operation(s) for connect.
  name: Abblix Connect API
  slug: abblix-connect-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/abblix/rules/abblix-rules.yml
  title: ''
  type: Spectral
  url: rules/abblix-rules.yml
- group: design
  href: https://artifacts.apis.io/abblix/json-ld/abblix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abblix-context.jsonld
- group: design
  href: https://artifacts.apis.io/abblix/vocabulary/abblix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abblix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/abblix/data-model/abblix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abblix-data-model.yml
- group: auth
  href: https://artifacts.apis.io/abblix/security/abblix-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/abblix-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/abblix/conformance/abblix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abblix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/abblix/llms/abblix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abblix-llms.txt
- group: auth
  href: https://artifacts.apis.io/abblix/well-known/abblix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/abblix-security.txt
- group: agent
  href: https://artifacts.apis.io/abblix/well-known/abblix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abblix-well-known.yml
- group: other
  href: https://artifacts.apis.io/abblix/hosts/abblix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abblix-hosts.yml
- group: other
  href: https://artifacts.apis.io/abblix/vendors/abblix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abblix-vendors.yml
- group: auth
  href: https://artifacts.apis.io/abblix/security/abblix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abblix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/abblix/security/abblix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abblix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.abblix.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.abblix.com/en/docs/introduction-to-abblix-oidc-server
- group: start
  title: ''
  type: GettingStarted
  url: https://www.abblix.com/en/docs/getting-started-guide
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.abblix.com/en/docs/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Abblix
- group: commercial
  title: ''
  type: Pricing
  url: https://www.abblix.com/en/oidc-server/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abblix.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abblix.com/en/terms
- group: commercial
  href: https://artifacts.apis.io/abblix/terms/abblix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abblix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abblix/privacy/abblix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abblix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abblix/eligibility/abblix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abblix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/abblix/data-license/abblix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abblix-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.abblix.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: 'Abblix builds identity infrastructure for .NET: Abblix OIDC Server, an OpenID Foundation certified OpenID Connect / OAuth 2.0 server library distributed on NuGet and deployed inside the customer''s own perimeter, and Abblix Account, a free hosted authentication service (passkeys, MFA) whose OpenID Provider publishes discovery metadata at account.abblix.com. Licensing is tiered Community (free), Pro and Enterprise, priced by company size.'
image: https://www.abblix.com/og/default.png
json_schemas:
- name: PostConnectTokenRequest
  property_count: 5
  slug: abblix-post-connect-token-request
jsonld:
- class_count: 1
  name: Abblix Context
  property_count: 5
  slug: abblix-context
layout: provider
modified: '2026-10-14'
name: Abblix
nav: Providers
network: true
overview: 'Abblix is listed with 1 API on the [APIs.io](https://apis.io/) network: Connect API. Tagged areas include Company, Identity, OpenID Connect, OAuth, and Authentication.


  The Abblix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Abblix''s developer surface includes documentation, getting-started guide, changelog, pricing, and 21 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Abblix API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: abblix-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 20.9
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 34.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/abblix/abblix-2026-11-03T120134.png
security:
- kind: domain-security
  name: Abblix Domain Security
  slug: abblix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Abblix Vulnerability Disclosure
  slug: abblix-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: abblix
tags:
- Company
- Identity
- OpenID Connect
- OAuth
- Authentication
- .NET
- Shared Signals
website: https://www.abblix.com
---

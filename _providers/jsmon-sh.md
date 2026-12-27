---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Jsmon API provides endpoints for scanning and managing external attack surface data as documented in the API reference.
  name: Jsmon API
  slug: api
- baseURL: https://api.jsmon.sh
  baseurl_source: declared
  description: 'Jsmon API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Jsmon API
  slug: jsmon-sh-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/jsmon-sh/plans/jsmon-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jsmon-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jsmon-sh/rules/jsmon-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/jsmon-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/jsmon-sh/json-ld/jsmon-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jsmon-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/jsmon-sh/vocabulary/jsmon-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jsmon-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jsmon-sh/data-model/jsmon-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jsmon-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/jsmon-sh/cli/jsmon-sh-cli.yml
  title: ''
  type: CLI
  url: cli/jsmon-sh-cli.yml
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/security/jsmon-sh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jsmon-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/authentication/jsmon-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jsmon-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/jsmon-sh/conformance/jsmon-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jsmon-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jsmon-sh/llms/jsmon-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jsmon-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/jsmon-sh/a2a/jsmon-sh-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jsmon-sh-a2a.yml
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/well-known/jsmon-sh-subdomains-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsmon-sh-subdomains-security.txt
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/well-known/jsmon-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsmon-sh-security.txt
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/well-known/jsmon-sh-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsmon-sh-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/well-known/jsmon-sh-blogs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsmon-sh-blogs-security.txt
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/well-known/jsmon-sh-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsmon-sh-app-security.txt
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/well-known/jsmon-sh-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsmon-sh-api-security.txt
- group: agent
  href: https://artifacts.apis.io/jsmon-sh/well-known/jsmon-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jsmon-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/jsmon-sh/hosts/jsmon-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jsmon-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/jsmon-sh/vendors/jsmon-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jsmon-sh-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.jsmon.sh/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jsmonhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://jsmon.sh/release-notes
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/security/jsmon-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jsmon-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jsmon-sh/security/jsmon-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jsmon-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jsmon.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jsmon.sh/
- group: commercial
  title: ''
  type: Pricing
  url: https://jsmon.sh/pricing
- group: company
  title: ''
  type: Blog
  url: https://blogs.jsmon.sh/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.jsmon.sh/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jsmon.sh/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jsmon.sh/terms-of-use
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.jsmon.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.jsmon.sh/.well-known/skills/index.json
coverage:
  detail: Docs at https://docs.jsmon.sh/ are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.jsmon.sh/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Jsmon provides an AI‑powered External Attack Surface Management (EASM) platform that gives security teams visibility into exposed JavaScript, hidden APIs, misconfigured cloud assets and shadow infrastructure. Their mission is to make the internet’s external attack surface visible and actionable for everyone from solo bug hunters to Fortune 500 security operations centers.
image: https://framerusercontent.com/images/k9dfmdWdJmEdOzBcAhsYivBsy8.png
json_schemas:
- name: PostApiV1ScanRequest
  property_count: 3
  slug: jsmon-sh-post-api-v1-scan-request
jsonld:
- class_count: 1
  name: Jsmon Sh Context
  property_count: 3
  slug: jsmon-sh-context
layout: provider
modified: '2026-11-13'
name: Jsmon
nav: Providers
network: true
overview: 'Jsmon is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Attack Surface, Artificial Intelligence, Monitoring, and Platform.


  The Jsmon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jsmon''s developer surface includes CLI, authentication, signup flow, changelog, documentation, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: Jsmon Plans Pricing
  plan_count: 4
  slug: jsmon-sh-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Jsmon API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: jsmon-sh-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 39.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 41.3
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jsmon-sh/jsmon-sh-2026-12-08T222037.png
security:
- kind: authentication
  name: Jsmon Authentication
  slug: jsmon-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Jsmon Domain Security
  slug: jsmon-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jsmon Vulnerability Disclosure
  slug: jsmon-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jsmon-sh
tags:
- Security
- Attack Surface
- Artificial Intelligence
- Monitoring
- Platform
website: https://jsmon.sh/
---

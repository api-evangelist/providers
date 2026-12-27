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
api_count: 1
apis:
- baseURL: https://api.axolo.co
  baseurl_source: declared
  description: Axolo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Axolo API
  slug: axolo-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/axolo/plans/axolo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axolo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/axolo/rules/axolo-rules.yml
  title: ''
  type: Spectral
  url: rules/axolo-rules.yml
- group: design
  href: https://artifacts.apis.io/axolo/json-ld/axolo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axolo-context.jsonld
- group: design
  href: https://artifacts.apis.io/axolo/vocabulary/axolo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axolo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/axolo/data-model/axolo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axolo-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://axolo.co/security
- group: design
  href: https://artifacts.apis.io/axolo/conformance/axolo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axolo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/axolo/llms/axolo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axolo-llms.txt
- group: other
  href: https://artifacts.apis.io/axolo/hosts/axolo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axolo-hosts.yml
- group: other
  href: https://artifacts.apis.io/axolo/vendors/axolo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axolo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axolo.co/tos
- group: operate
  title: ''
  type: Support
  url: https://help.axolo.co/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.axolo.co
- group: auth
  title: ''
  type: Security
  url: https://axolo.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axolo.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://axolo.co/pricing
- group: start
  title: ''
  type: Login
  url: https://api.axolo.co/signIn/slack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axolo-co
- group: operate
  title: ''
  type: ChangeLog
  url: https://axolo.co/blog/tags/changelog
- group: company
  title: ''
  type: Blog
  url: https://axolo.co/blog/p
- group: docs
  title: ''
  type: Documentation
  url: https://help.axolo.co/
- group: auth
  href: https://artifacts.apis.io/axolo/security/axolo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/axolo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/axolo/security/axolo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/axolo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/axolo/security/axolo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axolo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axolo.co
coverage:
  checked: '2026-12-10'
  detail: Documentation page https://axolo.co/docs returns HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://axolo.co/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Axolo provides a platform that integrates GitHub code reviews with Slack, creating dedicated pull‑request channels, automating reminders, and enhancing team collaboration. By linking development workflows to communication tools, Axolo helps engineering teams streamline review processes, reduce context‑switching, and improve code quality across repositories.
image: https://axolo.s3.eu-west-3.amazonaws.com/media/external/axolo-banner-url.png
json_schemas:
- name: PostV1EngineerOffboardRequest
  property_count: 2
  slug: axolo-post-v1-engineer-offboard-request
- name: PostV1EngineerOnboardRequest
  property_count: 3
  slug: axolo-post-v1-engineer-onboard-request
jsonld:
- class_count: 2
  name: Axolo Context
  property_count: 3
  slug: axolo-context
layout: provider
modified: '2026-12-10'
name: Axolo
nav: Providers
network: true
overview: 'Axolo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GitHub, Slack, Code Review, Pull Requests, and Developer Collaboration.


  The Axolo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Axolo''s developer surface includes support, pricing, changelog, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Axolo Plans Pricing
  plan_count: 4
  slug: axolo-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Axolo API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: axolo-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 41.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.7
  coverage:
    artifact_dirs: 19
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 43.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Axolo Domain Security
  slug: axolo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Axolo Vulnerability Disclosure
  slug: axolo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Axolo Trust Center
  slug: axolo-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: axolo
tags:
- GitHub
- Slack
- Code Review
- Pull Requests
- Developer Collaboration
- GitLab
website: https://axolo.co
---

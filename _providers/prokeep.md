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
api_count: 1
apis:
- baseURL: https://<subdomain>.prokeep.com
  baseurl_source: declared
  description: Prokeep API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Prokeep API
  slug: prokeep-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/prokeep/rules/prokeep-rules.yml
  title: ''
  type: Spectral
  url: rules/prokeep-rules.yml
- group: design
  href: https://artifacts.apis.io/prokeep/json-ld/prokeep-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prokeep-context.jsonld
- group: design
  href: https://artifacts.apis.io/prokeep/vocabulary/prokeep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prokeep-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prokeep/data-model/prokeep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prokeep-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.prokeep.com/security
- group: design
  href: https://artifacts.apis.io/prokeep/conformance/prokeep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prokeep-conformance.yml
- group: other
  href: https://artifacts.apis.io/prokeep/hosts/prokeep-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prokeep-hosts.yml
- group: other
  href: https://artifacts.apis.io/prokeep/vendors/prokeep-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prokeep-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prokeep.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.prokeep.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.prokeep.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prokeep.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.prokeep.com/team/sales
- group: company
  title: ''
  type: Blog
  url: https://www.prokeep.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.prokeep.com/solutions/coach/quick-and-easy-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prokeep.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prokeep
- group: auth
  href: https://artifacts.apis.io/prokeep/security/prokeep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prokeep-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prokeep/security/prokeep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prokeep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prokeep.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prokeep.com/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.prokeep.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Prokeep is an AI‑powered order engine platform designed for wholesale distributors in the construction and building‑materials industries. Founded in 2016, the company modernizes distributor‑customer communications by centralizing texts, emails, faxes and calls into a single interface, automating quotes, order processing and proactive sales outreach. The platform offers solutions for serving customers faster, centralizing data, driving sales, and coaching teams, with industry‑specific features for building‑materials, electrical, HVAC, and more.
image: https://www.prokeep.com/hubfs/hp%20featured%20image.png
json_schemas:
- name: PostRestV1MessagesRequest
  property_count: 3
  slug: prokeep-post-rest-v1-messages-request
- name: PostRestV1MessagesResponse
  property_count: 1
  slug: prokeep-post-rest-v1-messages-response
jsonld:
- class_count: 2
  name: Prokeep Context
  property_count: 4
  slug: prokeep-context
layout: provider
modified: '2026-12-20'
name: Prokeep
nav: Providers
network: true
overview: 'Prokeep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wholesale Distribution, AI Automation, Customer Communication, and Marketing Outreach.


  The Prokeep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prokeep''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Prokeep API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: prokeep-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 31.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 23.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prokeep Domain Security
  slug: prokeep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prokeep Trust Center
  slug: prokeep-trust-center
  summary_line: SOC 2
slug: prokeep
tags:
- Wholesale Distribution
- AI Automation
- Customer Communication
- Marketing Outreach
website: https://www.prokeep.com/
---

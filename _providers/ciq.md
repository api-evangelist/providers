---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://depot.ciq.com
  baseurl_source: declared
  description: The Agent API from CIQ — 1 operation(s) for agent.
  name: CIQ Agent API
  slug: ciq-agent-api
- baseURL: https://depot.ciq.com
  baseurl_source: declared
  description: The CIQ API API from CIQ — 2 operation(s) for ciq api.
  name: CIQ CIQ API
  slug: ciq-ciq-api-api
- baseURL: https://depot.ciq.com
  baseurl_source: declared
  description: The Data API from CIQ — 1 operation(s) for data.
  name: CIQ Data API
  slug: ciq-data-api
- baseURL: https://depot.ciq.com
  baseurl_source: declared
  description: The Dlv2 API from CIQ — 4 operation(s) for dlv2.
  name: CIQ Dlv2 API
  slug: ciq-dlv2-api
- baseURL: https://depot.ciq.com
  baseurl_source: declared
  description: The Models API from CIQ — 1 operation(s) for models.
  name: CIQ Models API
  slug: ciq-models-api
- baseURL: https://depot.ciq.com
  baseurl_source: declared
  description: The Path API from CIQ — 1 operation(s) for path.
  name: CIQ Path API
  slug: ciq-path-api
- baseURL: https://depot.ciq.com
  baseurl_source: declared
  description: The Sources API from CIQ — 1 operation(s) for sources.
  name: CIQ Sources API
  slug: ciq-sources-api
artifact_total: 15
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ciq.com/legal/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/ciq/plans/ciq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ciq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ciq/rules/ciq-rules.yml
  title: ''
  type: Spectral
  url: rules/ciq-rules.yml
- group: design
  href: https://artifacts.apis.io/ciq/json-ld/ciq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ciq-context.jsonld
- group: design
  href: https://artifacts.apis.io/ciq/vocabulary/ciq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ciq-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ciq/data-model/ciq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ciq-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ciq/changelog/ciq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ciq-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ciq/authentication/ciq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ciq-authentication.yml
- group: design
  href: https://artifacts.apis.io/ciq/conformance/ciq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ciq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ciq/llms/ciq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ciq-llms.txt
- group: auth
  href: https://artifacts.apis.io/ciq/well-known/ciq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ciq-security.txt
- group: auth
  href: https://artifacts.apis.io/ciq/well-known/ciq-internal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ciq-internal-security.txt
- group: agent
  href: https://artifacts.apis.io/ciq/well-known/ciq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ciq-well-known.yml
- group: other
  href: https://artifacts.apis.io/ciq/hosts/ciq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ciq-hosts.yml
- group: other
  href: https://artifacts.apis.io/ciq/vendors/ciq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ciq-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ciq.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://ciq.com/press
- group: other
  title: ''
  type: Leadership
  url: https://ciq.com/company/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ctrliq
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.ciq.com/?ref=resources&ref_cta=portal_home
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ciq.com/ciq-bridge/getting-started
- group: auth
  href: https://artifacts.apis.io/ciq/security/ciq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ciq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ciq/security/ciq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ciq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ciq.com
- group: company
  title: ''
  type: Blog
  url: https://ciq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ciq.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ciq.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ciq/terms/ciq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ciq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ciq/privacy/ciq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ciq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ciq/eligibility/ciq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ciq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ciq/data-license/ciq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ciq-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://ciq.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: CIQ provides a sovereign AI infrastructure platform built on Rocky Linux, offering secure, scalable solutions for enterprises, research institutions, and government agencies. Their product suite includes Rocky Linux Pro, Fuzzball, Warewulf Pro, Ascender Pro, and CIQ Bridge, along with long‑term support and migration services. CIQ focuses on open‑source ethos and partnerships with NVIDIA, AMD, and others, delivering a full stack for AI at scale.
finops:
- has_sources: true
  method: derived
  name: CIQ Finops
  primary_unit: subscription
  service_category: ''
  slug: ciq-finops
  template: false
image: https://ciq.com/og-image.png
json_schemas:
- name: GetV1ModelsResponse
  property_count: 2
  slug: ciq-get-v1-models-response
jsonld:
- class_count: 1
  name: Ciq Context
  property_count: 2
  slug: ciq-context
layout: provider
modified: '2026-10-08'
name: CIQ
nav: Providers
network: true
overview: 'CIQ is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Agent API, CIQ API, Data API, and 4 more. Tagged areas include Artificial Intelligence, Infrastructure, Open Source, Enterprise, and Cloud.


  The CIQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CIQ''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: CIQ Plans Pricing
  plan_count: 18
  slug: ciq-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: CIQ API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: ciq-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 45.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 22.1
    developer_ergonomics: 44.2
    discoverability: 92.9
    operational_transparency: 28.6
  previous_composite: 47.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ciq/ciq-2026-11-03T124158.png
security:
- kind: authentication
  name: CIQ Authentication
  slug: ciq-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CIQ Domain Security
  slug: ciq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CIQ Vulnerability Disclosure
  slug: ciq-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ciq
tags:
- Artificial Intelligence
- Infrastructure
- Open Source
- Enterprise
- Cloud
website: https://ciq.com/
---

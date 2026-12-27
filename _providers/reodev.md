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
    event_surface_described: verified
    idempotency: false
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Reo.dev low-code platform
  name: Reo.dev API
  slug: reo-dev-api
- baseURL: https://ingest.reo.dev
  baseurl_source: declared
  description: 'Reo.dev API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: Reo.dev API
  slug: reodev-api
artifact_total: 7
asyncapis:
- description: ''
  name: Reodev Webhooks
  slug: reodev-webhooks
common:
- group: design
  href: https://artifacts.apis.io/reodev/rules/reodev-rules.yml
  title: ''
  type: Spectral
  url: rules/reodev-rules.yml
- group: design
  href: https://artifacts.apis.io/reodev/json-ld/reodev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reodev-context.jsonld
- group: design
  href: https://artifacts.apis.io/reodev/vocabulary/reodev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reodev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reodev/asyncapi/reodev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reodev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reodev/data-model/reodev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reodev-data-model.yml
- group: design
  href: https://artifacts.apis.io/reodev/conformance/reodev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reodev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reodev/llms/reodev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reodev-llms.txt
- group: agent
  href: https://artifacts.apis.io/reodev/well-known/reodev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reodev-well-known.yml
- group: other
  href: https://artifacts.apis.io/reodev/hosts/reodev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reodev-hosts.yml
- group: other
  href: https://artifacts.apis.io/reodev/vendors/reodev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reodev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reo.dev/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reo.dev/
- group: start
  title: ''
  type: SignUp
  url: https://www.reo.dev/feature/signup-deanonymization
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reo.dev/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/johndoe
- group: company
  title: ''
  type: Blog
  url: https://www.reo.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reo.dev/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.reo.dev/
- group: auth
  href: https://artifacts.apis.io/reodev/security/reodev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reodev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reo.dev
- group: commercial
  href: https://artifacts.apis.io/reodev/terms/reodev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reodev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reodev/eligibility/reodev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reodev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reodev/ai-preferences/reodev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reodev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reodev/data-license/reodev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reodev-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found despite documentation pages.
  evidence:
  - status: 404
    url: https://api.reo.dev/openapi.json
  - status: 404
    url: https://api.reo.dev/openapi.yaml
  - status: 404
    url: https://api.reo.dev/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Reo.dev provides a low-code platform that enables developers to quickly build, test, and deploy APIs and integrations. The service offers visual workflow designers, pre-built connectors to popular SaaS services, and robust monitoring tools. Founded in 2022 and backed by Heavybit, Reo.dev aims to simplify API development for startups and enterprises alike, focusing on speed, scalability, and developer experience. Their platform includes features such as automated documentation, versioning, and security controls, making it a comprehensive solution for modern API-driven applications.
image: https://cdn.prod.website-files.com/67e6b65ee328bc6b91324c9a/6a58c7d586ec14acfc997712_Homepage%20-%20Opengraph.png
json_schemas:
- name: PostApiProductAggregateusageRequest
  property_count: 1
  slug: reodev-post-api-product-aggregateusage-request
jsonld:
- class_count: 1
  name: Reodev Context
  property_count: 1
  slug: reodev-context
layout: provider
modified: '2026-10-29'
name: Reo.dev
nav: Providers
network: true
overview: 'Reo.dev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Low-Code, API Platform, Integration, Developer Tools, and Startups.


  The Reo.dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Reo.dev''s developer surface includes signup flow, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Reo.dev API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: reodev-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 31.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 27.3
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 31.7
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reodev/reodev-2026-11-03T142150.png
security:
- kind: domain-security
  name: Reo.dev Domain Security
  slug: reodev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: reodev
tags:
- Low-Code
- API Platform
- Integration
- Developer Tools
- Startups
website: https://www.reo.dev
---

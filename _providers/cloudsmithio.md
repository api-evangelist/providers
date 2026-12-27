---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.cloudsmith.io
  baseurl_source: declared
  description: The Metadata API from Cloudsmithio — 1 operation(s) for metadata.
  name: Cloudsmithio Metadata API
  slug: cloudsmithio-metadata-api
- baseURL: https://api.cloudsmith.io
  baseurl_source: declared
  description: The Package API from Cloudsmithio — 1 operation(s) for package.
  name: Cloudsmithio Package API
  slug: cloudsmithio-package-api
- baseURL: https://api.cloudsmith.io
  baseurl_source: declared
  conformant_ops: 1
  description: The User API from Cloudsmithio — 2 operation(s) for user.
  name: Cloudsmithio User API
  slug: cloudsmithio-user-api
artifact_total: 15
asyncapis:
- description: ''
  name: Cloudsmithio Webhooks
  slug: cloudsmithio-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/cloudsmithio/plans/cloudsmithio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudsmithio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudsmithio/rate-limits/cloudsmithio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudsmithio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cloudsmithio/rules/cloudsmithio-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudsmithio-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudsmithio/json-ld/cloudsmithio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudsmithio-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudsmithio/vocabulary/cloudsmithio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudsmithio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cloudsmithio/asyncapi/cloudsmithio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudsmithio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cloudsmithio/data-model/cloudsmithio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudsmithio-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cloudsmithio/authentication/cloudsmithio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudsmithio-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudsmithio/conformance/cloudsmithio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudsmithio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudsmithio/llms/cloudsmithio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudsmithio-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudsmithio/well-known/cloudsmithio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudsmithio-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudsmithio/hosts/cloudsmithio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudsmithio-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudsmithio/vendors/cloudsmithio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudsmithio-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://cloudsmith.com/product/integrations/webhooks
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cloudsmith.com
- group: operate
  title: ''
  type: Support
  url: https://support.cloudsmith.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudsmith.com
- group: auth
  title: ''
  type: Security
  url: https://cloudsmith.com/blog/category/security/page/1
- group: company
  title: ''
  type: Newsroom
  url: https://cloudsmith.com/company/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudsmith-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloudsmith.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://cloudsmith.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudsmith.com/authentication/setup-cloudsmith-to-authenticate-with-oidc-in-github-actions
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudsmith.com/
- group: auth
  href: https://artifacts.apis.io/cloudsmithio/security/cloudsmithio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudsmithio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudsmith.com
- group: other
  href: https://artifacts.apis.io/cloudsmithio/compliance/cloudsmithio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cloudsmithio-compliance.yml
coverage:
  checked: '2026-10-09'
  detail: API documentation pages return JavaScript-rendered shells with no machine‑readable spec.
  evidence:
  - status: 302
    url: https://cloudsmith.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-09'
description: Cloudsmith is a fully-managed artifact management, software supply chain security, and software distribution platform. It provides secure, scalable, developer‑friendly solutions for managing packages, containers, and ML models, with features like vulnerability scanning, policy enforcement, and detailed observability. The service supports a wide range of formats and integrates with CI/CD pipelines, helping organizations protect their software supply chain from attacks and compliance issues.
finops:
- has_sources: true
  method: derived
  name: Cloudsmithio Finops
  primary_unit: subscription
  service_category: ''
  slug: cloudsmithio-finops
  template: false
image: https://cloudsmith.com/images/opengraph.png
json_schemas:
- name: GetUserSelfResponse
  property_count: 1
  slug: cloudsmithio-get-user-self-response
- name: PostMetadataValidateRequest
  property_count: 2
  slug: cloudsmithio-post-metadata-validate-request
- name: PostMetadataValidateResponse
  property_count: 3
  slug: cloudsmithio-post-metadata-validate-response
jsonld:
- class_count: 3
  name: Cloudsmithio Context
  property_count: 3
  slug: cloudsmithio-context
layout: provider
modified: '2026-10-09'
name: Cloudsmithio
nav: Providers
network: true
overview: 'Cloudsmithio is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Metadata API, Package API, and User API. Tagged areas include Artifact Management, Software Supply Chain, Security, DevOps, and Cloud.


  The Cloudsmithio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cloudsmithio''s developer surface includes authentication, support, changelog, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Cloudsmithio Plans Pricing
  plan_count: 5
  slug: cloudsmithio-plans-pricing
- name: Cloudsmithio Price Estimates
  plan_count: 0
  slug: cloudsmithio-price-estimates
random_paper: 20
rate_limits:
- limit_count: 6
  name: Cloudsmithio Rate Limits
  slug: cloudsmithio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Cloudsmithio API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: cloudsmithio-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 46.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.08
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 30.5
    developer_ergonomics: 39.5
    discoverability: 91.1
    operational_transparency: 83.3
  previous_composite: 48.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cloudsmithio/cloudsmithio-2026-11-03T124558.png
security:
- kind: authentication
  name: Cloudsmithio Authentication
  slug: cloudsmithio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloudsmithio Domain Security
  slug: cloudsmithio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloudsmithio
tags:
- Artifact Management
- Software Supply Chain
- Security
- DevOps
- Cloud
website: https://cloudsmith.com
---

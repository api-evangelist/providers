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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Sastrify platform provides SaaS management capabilities including software discovery, license optimization, vendor negotiations, and benchmark insights. It offers native integrations with accounti
  name: Sastrify Platform
  slug: sastrify-platform
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/sastrify/plans/sastrify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sastrify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sastrify/rate-limits/sastrify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sastrify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sastrify/finops/sastrify-finops.yml
  title: ''
  type: FinOps
  url: finops/sastrify-finops.yml
- group: auth
  href: https://artifacts.apis.io/sastrify/security/sastrify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sastrify-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sastrify
- group: company
  title: ''
  type: Website
  url: https://www.sastrify.com/
- group: other
  title: ''
  type: Platform
  url: https://www.sastrify.com/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sastrify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sastrify.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.sastrify.com/support/home
- group: start
  title: ''
  type: GettingStarted
  url: https://support.sastrify.com/support/solutions/folders/101000262118
- group: build
  title: ''
  type: Integrations
  url: https://www.sastrify.com/native-integrations
- group: operate
  title: ''
  type: FAQ
  url: https://support.sastrify.com/support/solutions/folders/101000267482
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Sastrify
- group: start
  title: ''
  type: Login
  url: https://app.sastrify.com/
- group: start
  title: ''
  type: Signup
  url: https://www.sastrify.com/
- group: design
  href: https://artifacts.apis.io/sastrify/vocabulary/sastrify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sastrify-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sastrify/json-ld/sastrify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sastrify-context.jsonld
- group: docs
  href: https://artifacts.apis.io/sastrify/json-schema/sastrify-saas-subscription-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sastrify-saas-subscription-schema.json
- group: design
  href: https://artifacts.apis.io/sastrify/json-structure/sastrify-saas-subscription-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sastrify-saas-subscription-structure.json
- group: agent
  title: ''
  type: LlmsText
  url: https://app.sastrify.com/llms.txt
created: '2026-03-16'
description: Sastrify is an AI-powered SaaS management and procurement platform that unites IT, Finance, and Procurement on one intelligent platform. It discovers every tool in an organization's stack, manages licenses and renewals, benchmarks spend automatically against market data, and provides procurement workflow automation to help companies optimize and control their software subscriptions. Sastrify integrates with accounting tools, SSO providers, and SaaS tools for usage analytics, spend visibility, and vendor negotiation support.
finops:
- has_sources: false
  method: generated
  name: Sastrify Finops
  primary_unit: request
  service_category: API
  slug: sastrify-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sastrify.png
json_schemas:
- name: SaaSSubscription
  property_count: 18
  slug: sastrify-saas-subscription
json_structures:
- name: Sastrify Saas Subscription Structure
  property_count: 0
  slug: sastrify-saas-subscription-structure
jsonld:
- class_count: 5
  name: Sastrify Context
  property_count: 21
  slug: sastrify-context
layout: provider
modified: '2026-05-02'
name: Sastrify
nav: Providers
network: true
overview: 'Sastrify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cost Optimization, License Management, Procurement, SaaS Management, and Software Spend.


  The Sastrify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sastrify''s developer surface includes pricing, engineering blog, support, getting-started guide, FAQ, GitHub presence, signup flow, and 14 more developer resources.'
plans:
- name: Sastrify Plans Pricing
  plan_count: 3
  slug: sastrify-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Sastrify Rate Limits
  slug: sastrify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sastrify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sastrify-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 23.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.79
  coverage:
    artifact_dirs: 15
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 23.5
    contract_quality: 17.5
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sastrify/sastrify-2026-06-20T193441.png
security:
- kind: domain-security
  name: Sastrify Domain Security
  slug: sastrify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sastrify
tags:
- Cost Optimization
- License Management
- Procurement
- SaaS Management
- Software Spend
- Vendor Management
website: https://www.sastrify.com/
---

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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 3
  name: Awtomic Agentic Access
  operation_count: 58
  slug: awtomic-agentic-access
  summary_line: 58 operations · 38 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.awtomic.com/
  baseurl_source: declared
  description: The Bundles API from Awtomic, for bundles.
  name: Awtomic Bundles API
  slug: awtomic-bundles-api
- baseURL: https://api.awtomic.com/
  baseurl_source: declared
  description: Endpoints for managing customers
  name: Awtomic Customers API
  slug: awtomic-customers-api
- baseURL: https://api.awtomic.com/
  baseurl_source: declared
  description: The Moments API from Awtomic, for moments.
  name: Awtomic Moments API
  slug: awtomic-moments-api
- baseURL: https://api.awtomic.com/
  baseurl_source: declared
  description: Endpoints for managing shop's selling plan groups
  name: Awtomic Selling plan groups API
  slug: awtomic-selling-plan-groups-api
- baseURL: https://api.awtomic.com/
  baseurl_source: declared
  description: Endpoints for managing subscriptions
  name: Awtomic Subscriptions API
  slug: awtomic-subscriptions-api
- baseURL: https://api.awtomic.com/
  baseurl_source: declared
  description: The Webhooks API from Awtomic, for webhooks.
  name: Awtomic Webhooks API
  slug: awtomic-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Awtomic Webhooks
  slug: awtomic-webhooks
common:
- group: other
  href: https://artifacts.apis.io/awtomic/capabilities/awtomic-capability-edges.yml
  title: Awtomic Business Capability Map
  type: CapabilityMap
  url: capabilities/awtomic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/awtomic/agentic-access/awtomic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/awtomic-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/awtomic/plans/awtomic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awtomic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/awtomic/rules/awtomic-rules.yml
  title: ''
  type: Spectral
  url: rules/awtomic-rules.yml
- group: design
  href: https://artifacts.apis.io/awtomic/json-ld/awtomic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/awtomic-context.jsonld
- group: design
  href: https://artifacts.apis.io/awtomic/vocabulary/awtomic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awtomic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/awtomic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/awtomic/asyncapi/awtomic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/awtomic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/awtomic/data-model/awtomic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awtomic-data-model.yml
- group: auth
  href: https://artifacts.apis.io/awtomic/authentication/awtomic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awtomic-authentication.yml
- group: design
  href: https://artifacts.apis.io/awtomic/errors/awtomic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/awtomic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/awtomic/conformance/awtomic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awtomic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awtomic/llms/awtomic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awtomic-llms.txt
- group: other
  href: https://artifacts.apis.io/awtomic/hosts/awtomic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awtomic-hosts.yml
- group: other
  href: https://artifacts.apis.io/awtomic/vendors/awtomic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awtomic-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.awtomic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.awtomic.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.awtomic.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.awtomic.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.awtomic.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.awtomic.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.awtomic.com/docs/troubleshooting-subscription-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.awtomic.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/awtomic
- group: auth
  href: https://artifacts.apis.io/awtomic/security/awtomic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awtomic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.awtomic.com
created: '2026-12-10'
description: Awtomic provides wineries and ecommerce brands with technology to turn repeat purchases into lasting customer relationships. Their platform enables wine clubs, allocations, memberships and subscriptions, built exclusively for Shopify, helping brands increase customer loyalty and recurring revenue through flexible subscription management and club experiences.
image: https://www.awtomic.com/og.jpg
json_schemas:
- name: AddressShopify
  property_count: 10
  slug: awtomic-address-shopify
- name: BillingAttemptDynamo
  property_count: 10
  slug: awtomic-billing-attempt-dynamo
- name: BundleDynamo
  property_count: 2
  slug: awtomic-bundle-dynamo
- name: Customer
  property_count: 14
  slug: awtomic-customer
- name: SellingPlanGroupListRDS
  property_count: 8
  slug: awtomic-selling-plan-group-list-rds
- name: SellingPlanGroupRDS
  property_count: 11
  slug: awtomic-selling-plan-group-rds
jsonld:
- class_count: 15
  name: Awtomic Context
  property_count: 67
  slug: awtomic-context
layout: provider
modified: '2026-12-10'
name: Awtomic
nav: Providers
network: true
overview: 'Awtomic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bundles API, Customers API, Moments API, and 3 more. Tagged areas include Company, Wine, Subscription, E-Commerce, and Shopify.


  The Awtomic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Awtomic''s developer surface includes authentication, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Awtomic Plans Pricing
  plan_count: 2
  slug: awtomic-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Awtomic API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: awtomic-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.78
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 80.9
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Awtomic Authentication
  slug: awtomic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Awtomic Domain Security
  slug: awtomic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: awtomic-cancel-subscription
  slug: awtomic-cancel-subscription
  url: https://artifacts.apis.io/awtomic/skills/awtomic-cancel-subscription.md
- name: awtomic-update-customer-address
  slug: awtomic-update-customer-address
  url: https://artifacts.apis.io/awtomic/skills/awtomic-update-customer-address.md
- name: awtomic-webhook-management
  slug: awtomic-webhook-management
  url: https://artifacts.apis.io/awtomic/skills/awtomic-webhook-management.md
slug: awtomic
tags:
- Company
- Wine
- Subscription
- E-Commerce
- Shopify
website: https://www.awtomic.com
---

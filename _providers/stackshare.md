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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The StackShare GraphQL API provides programmatic access to StackShare''s database of developer tools and company tech stacks. It exposes four primary capability areas: Leads (find companies using speci'
  name: StackShare GraphQL API
  slug: stackshare-graphql-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/stackshare/plans/stackshare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackshare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stackshare/rate-limits/stackshare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackshare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stackshare/finops/stackshare-finops.yml
  title: ''
  type: FinOps
  url: finops/stackshare-finops.yml
- group: auth
  href: https://artifacts.apis.io/stackshare/security/stackshare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackshare-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stackshare
- group: company
  title: StackShare Website
  type: Website
  url: https://stackshare.io/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://docs.stackshare.io/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.stackshare.io/reference/getting-started
- group: start
  title: Sign Up for API Access
  type: Signup
  url: https://stackshare.io/api
- group: commercial
  title: Pricing
  type: Pricing
  url: https://stackshare.io/pricing
- group: commercial
  title: Enterprise
  type: Pricing
  url: https://stackshare.io/enterprise
- group: auth
  title: Authentication
  type: Authentication
  url: https://docs.stackshare.io/reference/authentication
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://stackshare.io/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://stackshare.io/privacy
- group: company
  title: StackShare Blog
  type: Blog
  url: https://medium.com/@stackshareio
- group: other
  title: StackShare on X
  type: X
  url: https://twitter.com/stackshare
- group: build
  title: StackShare on GitHub
  type: GitHub
  url: https://github.com/stackshare
- group: commercial
  href: https://artifacts.apis.io/stackshare/terms/stackshare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stackshare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stackshare/privacy/stackshare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stackshare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stackshare/eligibility/stackshare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stackshare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stackshare/ai-preferences/stackshare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stackshare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stackshare/data-license/stackshare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stackshare-data-license.yml
created: '2026-03-24'
description: StackShare is a platform where developers and companies share information about the technologies and tools they use to build software. The StackShare GraphQL API provides programmatic access to StackShare's database of developer tools and company tech stacks, exposing Leads (find companies using specific tools), Enrichment (retrieve the full tech stack for a domain), Tools (query metadata about technologies), and Search capabilities.
examples:
- key_count: 4
  name: StackShare Enrichment Example
  slug: stackshare-enrichment-example
finops:
- has_sources: false
  method: generated
  name: StackShare Finops
  primary_unit: request
  service_category: API
  slug: stackshare-finops
  template: true
graphqls:
- description: 'The StackShare GraphQL API provides programmatic access to StackShare''s database of developer tools and company tech stacks. It exposes four primary capability areas: Leads (find companies using speci'
  name: StackShare GraphQL API
  slug: stackshare-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stackshare.png
json_schemas:
- name: StackShare Company
  property_count: 4
  slug: stackshare-company
- name: StackShare Tool
  property_count: 8
  slug: stackshare-tool
json_structures:
- name: StackShare Tool Structure
  property_count: 0
  slug: stackshare-tool-structure
jsonld:
- class_count: 11
  name: Stackshare Context
  property_count: 2
  slug: stackshare-context
layout: provider
modified: '2026-05-02'
name: StackShare
nav: Providers
network: true
overview: 'StackShare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Software Discovery, and Tech Stacks.


  The StackShare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StackShare''s developer surface includes documentation, getting-started guide, signup flow, pricing, authentication, engineering blog, GitHub presence, and 15 more developer resources.'
plans:
- name: StackShare Plans Pricing
  plan_count: 3
  slug: stackshare-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: StackShare Rate Limits
  slug: stackshare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: StackShare — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stackshare-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 30.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.61
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 30.6
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stackshare/stackshare-2026-10-11T192917.png
security:
- kind: domain-security
  name: StackShare Domain Security
  slug: stackshare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stackshare
tags:
- Developer Tools
- Software Discovery
- Tech Stacks
website: https://stackshare.io/
---

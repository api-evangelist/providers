---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/klamp/plans/klamp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klamp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/klamp/changelog/klamp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/klamp-changelog.yml
- group: design
  href: https://artifacts.apis.io/klamp/conventions/klamp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klamp-conventions.yml
- group: auth
  href: https://artifacts.apis.io/klamp/authentication/klamp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klamp-authentication.yml
- group: design
  href: https://artifacts.apis.io/klamp/conformance/klamp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klamp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klamp/llms/klamp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klamp-llms.txt
- group: other
  href: https://artifacts.apis.io/klamp/hosts/klamp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klamp-hosts.yml
- group: other
  href: https://artifacts.apis.io/klamp/vendors/klamp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klamp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/klamp/security/klamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klamp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klamp.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.klamp.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://klamp.ai/knowledge-base
- group: docs
  title: ''
  type: APIReference
  url: https://klamp.ai/knowledge-base
- group: start
  title: ''
  type: GettingStarted
  url: https://klamp.ai/embedded-ipaas
- group: operate
  title: ''
  type: Support
  url: https://klamp.ai/community-forum
- group: company
  title: ''
  type: Blog
  url: https://klamp.ai/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://klamp.ai/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://klamp.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://klamp.ai/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klamp.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klamp.ai/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/klamp/workspace
- group: commercial
  href: https://artifacts.apis.io/klamp/terms/klamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klamp/privacy/klamp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klamp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klamp/eligibility/klamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klamp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/klamp/data-license/klamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klamp-data-license.yml
coverage:
  checked: '2026-10-18'
  detail: The provider's documentation pages contain no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://klamp.ai/knowledge-base
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-17'
description: Klamp.ai provides an embedded iPaaS platform that enables seamless data migration and integration for SaaS products. It offers native connectors to hundreds of applications, allowing product teams to embed integration and migration capabilities directly into their offerings without extensive engineering effort. The solution supports AI‑mapped migrations, zero‑downtime data transfer, and a suite of tools for product managers, marketers, sales, and customer success teams to streamline workflows and enhance customer experiences.
image: https://storage.googleapis.com/klamp-cms-storage-bucket/og_image_5f21ef1888/og_image_5f21ef1888.png
layout: provider
modified: '2026-10-17'
name: Klamp.ai
nav: Providers
network: true
overview: 'Klamp.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, iPaaS, Data Migration, Software-as-a-Service, and Embedded Solutions.


  Klamp.ai''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 19 more developer resources.'
plans:
- name: Klamp.ai Plans Pricing
  plan_count: 2
  slug: klamp-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 31.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 32.3
  provenance:
    conformance: first-party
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klamp/klamp-2026-11-03T134437.png
security:
- kind: authentication
  name: Klamp.ai Authentication
  slug: klamp-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Klamp.ai Domain Security
  slug: klamp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klamp
tags:
- Integration
- iPaaS
- Data Migration
- Software-as-a-Service
- Embedded Solutions
website: https://klamp.ai/
---

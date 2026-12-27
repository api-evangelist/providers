---
access_model:
  confidence: medium
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - rate-limits
  - security
  - '{''url'': ''https://www.actioniq.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.uniphore.com/actioniq/ — a different registrable domain (actioniq.com -> uniphore.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The ActionIQ Profile API provides real-time access to customer identities, attributes, and audience membership within milliseconds. It powers inbound decisioning use cases such as web personalization '
  name: ActionIQ Profile API
  slug: profile-api
- description: ActionIQ provides a real-time REST API endpoint for streaming customer event data into the platform. The ingestion API supports push-based streaming from in-house systems, enabling businesses to captu
  name: ActionIQ Data Ingestion API
  slug: data-ingestion-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/actioniq/security/actioniq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actioniq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.actioniq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.actioniq.com/actioniq-help-center
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ActionIQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/actioniq
- group: company
  title: ''
  type: Blog
  url: https://www.actioniq.com/blog/
- group: other
  title: ''
  type: X
  url: https://twitter.com/actioniqinc
- group: operate
  title: ''
  type: Support
  url: https://www.uniphore.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uniphore.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uniphore.com/legal/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/actioniq/plans/actioniq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/actioniq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/actioniq/rate-limits/actioniq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/actioniq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/actioniq/finops/actioniq-finops.yml
  title: ''
  type: FinOps
  url: finops/actioniq-finops.yml
- group: agent
  href: https://artifacts.apis.io/actioniq/llms/actioniq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actioniq-llms.txt
- group: auth
  href: https://artifacts.apis.io/actioniq/security/actioniq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/actioniq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/actioniq/security/actioniq-trust-center.yml
  title: ''
  type: Compliance
  url: security/actioniq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/actioniq/security/actioniq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/actioniq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/actioniq/security/actioniq-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/actioniq-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/actioniq/conformance/actioniq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/actioniq-conformance.yml
- group: design
  href: https://artifacts.apis.io/actioniq/lifecycle/actioniq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/actioniq-lifecycle.yml
coverage:
  checked: '2026-08-13'
  detail: The ActionIQ API reference is a GitBook space at docs.actioniq.com/actioniq-help-center gated by an Auth0 visitor-auth integration — every path 307s to integrations.gitbook.com, then 302s to login.actioniq.com/authorize and ends on an Auth0 error page — while the live production host api.actioniq.com answers 403 Forbidden from AWS API Gateway on every path, so no OpenAPI, error catalog, or rate-limit header could be read anonymously.
  evidence:
  - status: 400
    url: https://docs.actioniq.com/actioniq-help-center
  - status: 403
    url: https://api.actioniq.com/openapi.json
  - status: 301
    url: https://www.actioniq.com/library/
  - status: 200
    url: https://status.actioniq.com/
  reason: customer-only-docs
  state: gated
created: '2026-06-13'
description: ActionIQ is an enterprise customer data platform (CDP) that provides a REST API for managing customer profiles, building audiences, orchestrating campaigns, and activating data across marketing channels. The platform offers a Profile API for real-time personalization, enabling businesses to access customer identities, attributes, and audience membership within milliseconds to power web personalization, call center decisioning, and real-time customer experiences. ActionIQ was acquired by Uniphore in December 2024 and is now offered as part of Uniphore's composable CDP platform.
finops:
- has_sources: false
  method: generated
  name: ActionIQ Finops
  primary_unit: ''
  service_category: ''
  slug: actioniq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/actioniq.png
jsonld:
- class_count: 0
  name: Actioniq Context
  property_count: 7
  slug: actioniq-context
layout: provider
modified: '2026-08-13'
name: ActionIQ
nav: Providers
network: true
overview: 'ActionIQ is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Data Platform, CDP, Audience Management, Real-Time Personalization, and Marketing Orchestration.


  The ActionIQ catalog on APIs.io includes 1 JSON-LD context.


  ActionIQ''s developer surface includes documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: ActionIQ Plans Pricing
  plan_count: 1
  slug: actioniq-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: ActionIQ Rate Limits
  slug: actioniq-rate-limits
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 24.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.0
    catalog_earned_first_party: 8.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 7.9
    developer_ergonomics: 10.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 27.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/actioniq/actioniq-2026-06-20T164035.png
security:
- kind: domain-security
  name: ActionIQ Domain Security
  slug: actioniq-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ActionIQ Vulnerability Disclosure
  slug: actioniq-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: ActionIQ Trust Center
  slug: actioniq-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 27701:2019, ISO/IEC 27017:2015, ISO/IEC 27018:2019, PCI DSS v4.0.1, HIPAA, GDPR, NIST CSF, CASA Tier 2, EU AI Act, FIPS 140-2, FIPS 140-3
slug: actioniq
tags:
- Customer Data Platform
- CDP
- Audience Management
- Real-Time Personalization
- Marketing Orchestration
- Data Activation
- Enterprise
- REST API
website: https://www.actioniq.com
---

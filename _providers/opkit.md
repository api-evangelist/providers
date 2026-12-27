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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Opkit Agentic Access
  operation_count: 15
  slug: opkit-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.opkit.co/v1
  baseurl_source: declared
  description: Read structured benefit details from completed eligibility inquiries.
  name: Opkit Benefits API
  slug: opkit-benefits-api
- baseURL: https://api.opkit.co/v1
  baseurl_source: declared
  description: Create and retrieve real-time insurance eligibility inquiries.
  name: Opkit Eligibility Inquiries API
  slug: opkit-eligibility-inquiries-api
- baseURL: https://api.opkit.co/v1
  baseurl_source: declared
  description: Manage patient records that are the subject of eligibility inquiries.
  name: Opkit Patients API
  slug: opkit-patients-api
- baseURL: https://api.opkit.co/v1
  baseurl_source: declared
  description: Look up insurance carriers (payers) Opkit connects to.
  name: Opkit Payers API
  slug: opkit-payers-api
- baseURL: https://api.opkit.co/v1
  baseurl_source: declared
  description: Register and manage webhook endpoints for event notifications.
  name: Opkit Webhooks API
  slug: opkit-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: Opkit Benefits API
  slug: open-opkit-benefits-api
- collection_type: open
  name: Opkit Benefits Eligibility Inquiries API
  slug: open-opkit-eligibility-inquiries-api
- collection_type: open
  name: Opkit Benefits Patients API
  slug: open-opkit-patients-api
- collection_type: open
  name: Opkit Benefits Payers API
  slug: open-opkit-payers-api
- collection_type: open
  name: Opkit Benefits Webhooks API
  slug: open-opkit-webhooks-api
- collection_type: open
  name: Opkit API
  slug: open-opkit
common:
- group: other
  href: https://artifacts.apis.io/opkit/capabilities/opkit-capability-edges.yml
  title: Opkit Business Capability Map
  type: CapabilityMap
  url: capabilities/opkit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opkit/agentic-access/opkit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opkit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opkit/security/opkit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opkit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opkit/authentication/opkit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opkit-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opkit
- group: company
  title: ''
  type: Website
  url: https://www.opkit.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opkit.co
- group: commercial
  href: https://artifacts.apis.io/opkit/plans/opkit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opkit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opkit/rate-limits/opkit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opkit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opkit/finops/opkit-finops.yml
  title: ''
  type: FinOps
  url: finops/opkit-finops.yml
created: '2026-06-21'
description: Opkit was a healthcare automation company that built an automated health insurance verification platform purpose-built for telehealth companies and virtual medical practices. The Opkit REST API let engineering teams run insurance eligibility checks, read benefits, look up payers, manage patients, and receive webhook events programmatically. Opkit (YC S21) later pivoted to a generative-AI healthcare call center and was acqui-hired by 11x in late 2024, after which the platform was wound down. This catalog documents the API as it was publicly described while it was operating.
finops:
- has_sources: true
  method: generated
  name: Opkit Finops
  primary_unit: ''
  service_category: Healthcare and Insurance Verification
  slug: opkit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opkit.png
layout: provider
modified: '2026-06-21'
name: Opkit
nav: Providers
network: true
overview: 'Opkit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Benefits API, Eligibility Inquiries API, Patients API, and 2 more. Tagged areas include Healthcare, Insurance, Eligibility, Benefits, and Verification.


  The Opkit catalog on APIs.io includes 1 Spectral governance ruleset.


  Opkit''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Opkit Plans Pricing
  plan_count: 1
  slug: opkit-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Opkit Rate Limits
  slug: opkit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Opkit API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: opkit-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Opkit Authentication
  slug: opkit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Opkit Domain Security
  slug: opkit-domain-security
  summary_line: no transport/DNS hardening detected
slug: opkit
tags:
- Healthcare
- Insurance
- Eligibility
- Benefits
- Verification
- Telehealth
- Defunct
website: https://www.opkit.co
---

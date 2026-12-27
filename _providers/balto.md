---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
api_count: 1
apis:
- description: Balto's Call Data API gives customers programmatic access to their historical call records so they can transfer, analyse and activate that data in a CRM, data warehouse or any system that accepts API-
  name: Balto Call Data API
  slug: balto-call-data-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://balto.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.balto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.balto.ai/docs/
- group: build
  title: ''
  type: Integrations
  url: https://www.balto.ai/integrations/
- group: operate
  title: ''
  type: Support
  url: https://www.balto.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.balto.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BaltoSoftware
- group: start
  title: ''
  type: Login
  url: https://login.balto.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.balto.ai/get-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.balto.ai/terms/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.balto.ai/terms/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.balto.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.balto.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://www.balto.ai/security/
- group: design
  href: https://artifacts.apis.io/balto/lifecycle/balto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/balto-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/balto/security/balto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/balto-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/balto/llms/balto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/balto-llms.txt
- group: design
  href: https://artifacts.apis.io/balto/conformance/balto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/balto-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/balto/plans/balto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/balto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/balto/rate-limits/balto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/balto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/balto/terms/balto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/balto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/balto/privacy/balto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/balto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/balto/compliance/balto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/balto-compliance.yml
- group: other
  href: https://artifacts.apis.io/balto/eligibility/balto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/balto-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/balto/data-license/balto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/balto-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Balto's ReadMe-hosted Docs Hub at docs.balto.ai HTTP 302s every path — including /reference and /openapi.json — to https://login.balto.ai/?redirect=, and Balto's own Download & Support page states the hub holding its "Full API Documentation" is "available exclusively to current customers with Balto Cloud login credentials".
  evidence:
  - status: 302
    url: https://docs.balto.ai/reference
  - status: 302
    url: https://docs.balto.ai/openapi.json
  - status: 200
    url: https://www.balto.ai/download-balto/
  - status: 200
    url: https://status.balto.ai/api/v2/components.json
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Balto is a contact center AI platform that pairs live human agents with real-time AI to improve conversation quality, compliance, efficiency, and revenue. Its unified system delivers real-time agent guidance (Agent Assist), automated quality assurance that auto-scores 100% of interactions, real-time compliance monitoring and risk alerting, AI coaching, call summarization (Real-Time Notetaker), omnichannel voice and digital support, and a Voice AI Agent (Togo) for high-volume repeatable calls. Balto integrates with 50+ contact center (CCaaS) platforms including Five9, Genesys, Amazon Connect, NICE inContact, RingCentral, and Convoso, and exposes a Call Data API for exporting historical call records into external systems and data warehouses. Founded in St. Louis, Balto is backed by Sierra Ventures. This profile was enriched from Balto's public web surface; the Docs Hub at docs.balto.ai is a ReadMe-hosted site that redirects every path, including /reference and /openapi.json, to
  login.balto.ai, and Balto states the hub — which holds its full API documentation — is available exclusively to current customers with Balto Cloud credentials, so no public OpenAPI, GraphQL, AsyncAPI or MCP contract was available to harvest.
image: https://cdn.sanity.io/images/jnw43o37/production/b992c6f0d9016403311c1da51bd5bef4effc8988-1200x630.png
layout: provider
modified: '2026-08-14'
name: Balto
nav: Providers
network: true
overview: 'Balto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Contact Center, Conversation Intelligence, and Agent Assist.


  Balto''s developer surface includes documentation, support, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: Balto Plans Pricing
  plan_count: 0
  slug: balto-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Balto Rate Limits
  slug: balto-rate-limits
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 17.9
      score: 18.6
      weight: 0.15
    base: 24.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 24.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/balto/balto-2026-07-25T202318.png
security:
- kind: domain-security
  name: Balto Domain Security
  slug: balto-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Balto Trust Center
  slug: balto-trust-center
  summary_line: SOC 2, HIPAA, PCI DSS
slug: balto
tags:
- Company
- Artificial Intelligence
- Contact Center
- Conversation Intelligence
- Agent Assist
- Real-Time Guidance
- Quality Assurance
- Compliance
- Call Center
- CCaaS
- Voice AI
website: https://balto.ai/
---

---
access_model:
  confidence: high
  label: Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - https://www.opensense.com/pricing
  - https://www.opensense.com/demo
  trial: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/opensense-formerly-sendergen/rate-limits/opensense-formerly-sendergen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opensense-formerly-sendergen-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.opensense.com/
- group: operate
  title: ''
  type: Support
  url: https://help.opensense.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opensense.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.opensense.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.opensense.com
- group: start
  title: ''
  type: SignUp
  url: https://www.opensense.com/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opensense.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opensense.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opensense.com
- group: design
  href: https://artifacts.apis.io/opensense-formerly-sendergen/lifecycle/opensense-formerly-sendergen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opensense-formerly-sendergen-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/opensense-formerly-sendergen/security/opensense-formerly-sendergen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opensense-formerly-sendergen-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.opensense.com/security
- group: auth
  href: https://artifacts.apis.io/opensense-formerly-sendergen/security/opensense-formerly-sendergen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opensense-formerly-sendergen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opensense-formerly-sendergen/security/opensense-formerly-sendergen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opensense-formerly-sendergen-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.opensense.com/security
- group: docs
  title: ''
  type: Documentation
  url: https://help.opensense.com/
- group: agent
  href: https://artifacts.apis.io/opensense-formerly-sendergen/llms/opensense-formerly-sendergen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opensense-formerly-sendergen-llms.txt
- group: commercial
  href: https://artifacts.apis.io/opensense-formerly-sendergen/plans/opensense-formerly-sendergen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opensense-formerly-sendergen-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/opensense-formerly-sendergen/authentication/opensense-formerly-sendergen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opensense-formerly-sendergen-authentication.yml
- group: design
  href: https://artifacts.apis.io/opensense-formerly-sendergen/conformance/opensense-formerly-sendergen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opensense-formerly-sendergen-conformance.yml
- group: other
  href: https://artifacts.apis.io/opensense-formerly-sendergen/privacy/opensense-formerly-sendergen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opensense-formerly-sendergen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opensense-formerly-sendergen/compliance/opensense-formerly-sendergen-compliance.yml
  title: ''
  type: Attestations
  url: compliance/opensense-formerly-sendergen-compliance.yml
coverage:
  checked: '2026-08-13'
  detail: Opensense advertises a "robust API" on opensense.com/integrations and in its own llms.txt, but the only documented way to get a credential is the Zapier setup page, which says an Opensense integration specialist will provide an API key — there is no developer portal, no API reference among the 190 pages indexed in help.opensense.com/llms.txt, and api.opensense.com 302s to the marketing site with every spec path returning text/plain "Not Found".
  evidence:
  - status: 404
    url: https://api.opensense.com/openapi.json
  - status: 302
    url: https://api.opensense.com/
  - status: 200
    url: https://help.opensense.com/docs/zapier-integration.md
  - status: 200
    url: https://www.opensense.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Opensense (formerly SenderGen) is an email signature management platform that centrally governs email signatures, banners, and digital business cards across Microsoft 365 and Google Workspace. It lets IT enforce on-brand, compliant signatures while marketing and sales teams run targeted campaigns, track engagement, and connect to CRM and marketing platforms such as Salesforce, HubSpot, Marketo, and Outreach. Opensense is SOC 2 Type II attested, operates under GDPR and CCPA, and is the only email signature platform running inside Microsoft 365 GCC High for ITAR, DFARS, CMMC and FedRAMP-driven tenants. It advertises a REST API for custom integrations and serves an llms.txt on both its marketing and documentation hosts, but publishes no developer portal, no API reference and no machine-readable specification; API keys are issued manually by an Opensense integration specialist.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opensense-formerly-sendergen.png
layout: provider
modified: '2026-08-13'
name: Opensense (formerly SenderGen)
nav: Providers
network: true
overview: 'Opensense (formerly SenderGen) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Signature Management, Email Marketing, Brand Management, and Sales Enablement.


  Opensense (formerly SenderGen)''s developer surface includes support, pricing, engineering blog, signup flow, documentation, authentication, and 17 more developer resources.'
plans:
- name: Opensense (formerly SenderGen) Plans Pricing
  plan_count: 0
  slug: opensense-formerly-sendergen-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Opensense (formerly SenderGen) Rate Limits
  slug: opensense-formerly-sendergen-rate-limits
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 25.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 28.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opensense-formerly-sendergen/opensense-formerly-sendergen-2026-08-07T190637.png
security:
- kind: authentication
  name: Opensense (formerly SenderGen) Authentication
  slug: opensense-formerly-sendergen-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Opensense (formerly SenderGen) Domain Security
  slug: opensense-formerly-sendergen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opensense (formerly SenderGen) Vulnerability Disclosure
  slug: opensense-formerly-sendergen-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Opensense (formerly SenderGen) Trust Center
  slug: opensense-formerly-sendergen-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP, GDPR
slug: opensense-formerly-sendergen
tags:
- Company
- Email Signature Management
- Email Marketing
- Brand Management
- Sales Enablement
- Marketing
- Email
website: https://www.opensense.com/
---

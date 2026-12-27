---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: false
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
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Clinic-facing integration surface of the Oto provider platform. Oto sends signed JSON webhooks (lead.created; tfi.completed announced as coming soon) to a URL a clinic configures in the Oto dashboard '
  name: Oto Partner API and Webhooks
  slug: oto-partner-api
artifact_total: 7
asyncapis:
- description: ''
  name: Oto Webhooks
  slug: oto-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/oto/plans/oto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oto-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oto/asyncapi/oto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oto-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/oto/security/oto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oto-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://joinoto.com/security
- group: agent
  href: https://artifacts.apis.io/oto/llms/oto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oto-llms.txt
- group: auth
  href: https://artifacts.apis.io/oto/well-known/oto-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oto-www-security.txt
- group: auth
  href: https://artifacts.apis.io/oto/well-known/oto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oto-security.txt
- group: auth
  href: https://artifacts.apis.io/oto/well-known/oto-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oto-help-security.txt
- group: agent
  href: https://artifacts.apis.io/oto/well-known/oto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oto-well-known.yml
- group: other
  href: https://artifacts.apis.io/oto/hosts/oto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oto-hosts.yml
- group: build
  href: https://artifacts.apis.io/oto/integrations/oto-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oto/vendors/oto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oto/security/oto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oto/security/oto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinoto.com
- group: operate
  title: ''
  type: Support
  url: https://help.joinoto.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://help.joinoto.com/en/collections/19686475-technical
- group: commercial
  title: ''
  type: Pricing
  url: https://joinoto.com/pricing
- group: start
  title: ''
  type: Login
  url: https://joinoto.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinoto.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinoto.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://joinoto.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://joinoto.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://joinoto.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://joinoto.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://joinoto.com/privacy
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://joinoto.com/accessibility
created: '2026-12-23'
description: 'Oto Health makes Oto, an app-based tinnitus program delivered through participating audiology clinics: an adjustable sound library, daily audio sessions on education, relaxation and mindfulness, and exercises drawing on cognitive behavioral techniques, with progress a clinician reviews at follow-up through the Oto Pro dashboard. For clinics it offers outbound webhooks (lead notifications signed with HMAC-SHA256) for CRMs and automation platforms, and its vulnerability disclosure policy names a partner API at api.joinoto.com that has no public documentation.'
image: https://joinoto.com/favicon.ico
layout: provider
modified: '2026-12-23'
name: Oto Health
nav: Providers
network: true
overview: 'Oto Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Tinnitus, and Audiology.


  The Oto Health catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Oto Health''s developer surface includes support, documentation, pricing, and 24 more developer resources.'
plans:
- name: Oto Health Plans Pricing
  plan_count: 3
  slug: oto-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Oto Health Rate Limits
  slug: oto-rate-limits
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.08
      facet: regulatory
      mean: 12.1
      score: 39.3
      weight: 0.15
    base: 36.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 14.0
    discoverability: 83.9
    operational_transparency: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oto Health Domain Security
  slug: oto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oto Health Vulnerability Disclosure
  slug: oto-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Oto Health Trust Center
  slug: oto-trust-center
  summary_line: trust center published
slug: oto
tags:
- Company
- Healthcare
- Digital Health
- Tinnitus
- Audiology
- Mobile App
- Webhook
- HIPAA
website: https://joinoto.com
---

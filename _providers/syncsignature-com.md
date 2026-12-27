---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for SyncSignature's email signature management platform.
  name: SyncSignature API
  slug: syncsignature-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/syncsignature-com/plans/syncsignature-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syncsignature-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://syncsignature.com/security/
- group: agent
  href: https://artifacts.apis.io/syncsignature-com/llms/syncsignature-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syncsignature-com-llms.txt
- group: other
  href: https://artifacts.apis.io/syncsignature-com/a2a/syncsignature-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/syncsignature-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/syncsignature-com/well-known/syncsignature-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syncsignature-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/syncsignature-com/hosts/syncsignature-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syncsignature-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/syncsignature-com/vendors/syncsignature-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syncsignature-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syncsignature.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://syncsignature.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syncsignature.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://syncsignature.com/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://syncsignature.com/team/
- group: company
  title: ''
  type: Blog
  url: https://syncsignature.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.syncsignature.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.syncsignature.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/syncsignature-com/security/syncsignature-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/syncsignature-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/syncsignature-com/security/syncsignature-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/syncsignature-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/syncsignature-com/security/syncsignature-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syncsignature-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syncsignature.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.syncsignature.com/mcp
  - status: 401
    url: https://mcp.syncsignature.com/mcp
  - status: 200
    url: https://syncsignature.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: SyncSignature provides email signature management software for teams using Google Workspace and Microsoft 365, along with a free signature generator for Gmail, Outlook, and Apple Mail. It enables centralized control of email signatures, banner campaigns, analytics, and compliance features for businesses.
image: https://syncsignature.com/homepage/sync-signature-homepage-hero.webp
layout: provider
modified: '2026-11-26'
name: SyncSignature
nav: Providers
network: true
overview: 'SyncSignature is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Signature, Software-as-a-Service, Google Workspace, Microsoft 365, and Team Management.


  SyncSignature''s developer surface includes pricing, engineering blog, documentation, API reference, and 15 more developer resources.'
plans:
- name: SyncSignature Plans Pricing
  plan_count: 2
  slug: syncsignature-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 22.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 25.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SyncSignature Domain Security
  slug: syncsignature-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SyncSignature Vulnerability Disclosure
  slug: syncsignature-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: SyncSignature Trust Center
  slug: syncsignature-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: syncsignature-com
tags:
- Email Signature
- Software-as-a-Service
- Google Workspace
- Microsoft 365
- Team Management
website: https://syncsignature.com/
---
